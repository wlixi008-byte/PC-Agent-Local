"""Main PCAgent class for orchestrating PC automation."""

import json
import traceback
from dataclasses import dataclass
from typing import Any, Callable

from actions import ActionHandler
from config import get_messages, get_system_prompt
from model import ModelClient, ModelConfig
from model.client import MessageBuilder
from memory_manager import MemoryManager


@dataclass
class AgentConfig:
    """Configuration for the PCAgent."""

    max_steps: int = 100
    lang: str = "cn"
    system_prompt: str | None = None
    verbose: bool = True

    def __post_init__(self):
        if self.system_prompt is None:
            self.system_prompt = get_system_prompt(self.lang)


@dataclass
class StepResult:
    """Result of a single agent step."""

    success: bool
    finished: bool
    action: dict[str, Any] | None
    thinking: str
    message: str | None = None


class PCAgent:
    """
    AI-powered agent for automating PC interactions.

    The agent uses a language model to understand user requests and
    decide on actions to complete user tasks.

    Args:
        model_config: Configuration for the AI model.
        agent_config: Configuration for the agent behavior.
        confirmation_callback: Optional callback for sensitive action confirmation.

    Example:
        >>> from pc_agent import PCAgent
        >>> from pc_agent.model import ModelConfig
        >>>
        >>> model_config = ModelConfig(base_url="http://localhost:8000/v1")
        >>> agent = PCAgent(model_config)
        >>> agent.run("打开浏览器并搜索天气")
    """

    def __init__(
        self,
        model_config: ModelConfig | None = None,
        agent_config: AgentConfig | None = None,
        confirmation_callback: Callable[[str], bool] | None = None,
    ):
        self.model_config = model_config or ModelConfig()
        self.agent_config = agent_config or AgentConfig()

        self.model_client = ModelClient(self.model_config)
        self.action_handler = ActionHandler(
            confirmation_callback=confirmation_callback,
        )

        self._context: list[dict[str, Any]] = []
        self._step_count = 0

    def run(self, task: str) -> str:
        """
        Run the agent to complete a task.

        Args:
            task: Natural language description of the task.

        Returns:
            Final message from the agent.
        """
        self._context = []
        self._step_count = 0

        # First step with user prompt
        result = self._execute_step(task, is_first=True)

        if result.finished:
            return result.message or "任务完成"

        # Continue until finished or max steps reached
        while self._step_count < self.agent_config.max_steps:
            result = self._execute_step(is_first=False)

            if result.finished:
                return result.message or "任务完成"

        return "已达到最大步数"

    def step(self, task: str | None = None) -> StepResult:
        """
        Execute a single step of the agent.

        Useful for manual control or debugging.

        Args:
            task: Task description (only needed for first step).

        Returns:
            StepResult with step details.
        """
        is_first = len(self._context) == 0

        if is_first and not task:
            raise ValueError("第一步需要提供任务描述")

        return self._execute_step(task, is_first)

    def reset(self) -> None:
        """Reset the agent state for a new task."""
        self._context = []
        self._step_count = 0

    def _execute_step(
        self, user_prompt: str | None = None, is_first: bool = False
    ) -> StepResult:
        """Execute a single step of the agent loop."""
        self._step_count += 1

        # Build messages
        if is_first:
            self._context.append(
                MessageBuilder.create_system_message(self.agent_config.system_prompt)
            )

            self._context.append(
                MessageBuilder.create_user_message(
                    text=user_prompt,
                )
            )
        else:
            # For PC, we don't need screenshot as input for now
            self._context.append(
                MessageBuilder.create_user_message(
                    text="继续执行任务",
                )
            )

        # Get model response
        try:
            msgs = get_messages(self.agent_config.lang)
            print("\n" + "=" * 50)
            print(f"💭 {msgs['thinking']}:")
            print("-" * 50)
            response = self.model_client.request(self._context)
        except Exception as e:
            if self.agent_config.verbose:
                traceback.print_exc()
            return StepResult(
                success=False,
                finished=True,
                action=None,
                thinking="",
                message=f"模型错误: {e}",
            )

        # Parse action from response
        try:
            action = parse_action(response.action)
        except ValueError:
            if self.agent_config.verbose:
                traceback.print_exc()
            action = finish(message=response.action)

        if self.agent_config.verbose:
            # Print thinking process
            print("-" * 50)
            print(f"🎯 {msgs['action']}:")
            print(json.dumps(action, indent=2, ensure_ascii=False))
            print("=" * 50)

        # Execute action
        try:
            result = self.action_handler.execute(action)
        except Exception as e:
            return StepResult(
                success=False,
                finished=False,
                action=action,
                thinking=response.thinking,
                message=f"执行失败: {e}",
            )

        # Add action result to context
        self._context.append(
            MessageBuilder.create_assistant_message(
                text=response.thinking,
                action=action,
            )
        )

        self._context.append(
            MessageBuilder.create_system_message(
                f"Action executed: {result.message}",
            )
        )

        return StepResult(
            success=result.success,
            finished=result.should_finish,
            action=action,
            thinking=response.thinking,
            message=result.message,
        )


def parse_action(action_str: str) -> dict:
    """Parse action string from model response."""
    try:
        return json.loads(action_str)
    except json.JSONDecodeError:
        # Try to extract JSON from text
        import re
        json_match = re.search(r'\{[^}]*\}', action_str)
        if json_match:
            return json.loads(json_match.group())
        raise ValueError(f"无法解析动作: {action_str}")


def finish(message: str = "任务完成") -> dict:
    """Create a finish action."""
    return {"_metadata": "finish", "message": message}


def do(action_name: str, **kwargs) -> dict:
    """Create a do action."""
    action = {"_metadata": "do", "action": action_name}
    action.update(kwargs)
    return action