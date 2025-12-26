"""Model client for interacting with AI models."""

import json
from dataclasses import dataclass
from typing import Any, List, Optional
import requests


@dataclass
class ModelConfig:
    """Configuration for the model client."""

    base_url: str = "http://localhost:8000/v1"
    api_key: Optional[str] = None
    model: str = "gpt-3.5-turbo"
    temperature: float = 0.7
    max_tokens: int = 1000


@dataclass
class ModelResponse:
    """Response from the AI model."""

    thinking: str
    action: str
    raw_response: Any = None


class MessageBuilder:
    """Utility class for building messages for the model."""

    @staticmethod
    def create_system_message(content: str) -> dict:
        """Create a system message."""
        return {
            "role": "system",
            "content": content,
        }

    @staticmethod
    def create_user_message(text: str, image_base64: Optional[str] = None) -> dict:
        """Create a user message with optional image."""
        if image_base64:
            return {
                "role": "user",
                "content": [
                    {"type": "text", "text": text},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"}},
                ],
            }
        else:
            return {
                "role": "user",
                "content": text,
            }

    @staticmethod
    def create_assistant_message(text: str, action: Optional[dict] = None) -> dict:
        """Create an assistant message with optional action."""
        content = text
        if action:
            content += f"\n\nAction: {json.dumps(action, ensure_ascii=False)}"
        
        return {
            "role": "assistant",
            "content": content,
        }


class ModelClient:
    """Client for interacting with AI models via API."""

    def __init__(self, config: ModelConfig):
        self.config = config
        self.session = requests.Session()
        if config.api_key:
            self.session.headers["Authorization"] = f"Bearer {config.api_key}"
        self.session.headers["Content-Type"] = "application/json"

    def request(self, messages: List[dict]) -> ModelResponse:
        """Send a request to the AI model."""
        payload = {
            "model": self.config.model,
            "messages": messages,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }

        try:
            response = self.session.post(
                f"{self.config.base_url}/chat/completions",
                json=payload,
                timeout=30,
            )
            response.raise_for_status()
            response_data = response.json()

            # Extract content
            content = response_data["choices"][0]["message"]["content"]
            
            # Split thinking and action
            thinking, action = self._parse_response(content)

            return ModelResponse(
                thinking=thinking,
                action=action,
                raw_response=response_data,
            )
        except Exception as e:
            raise RuntimeError(f"Model request failed: {e}")

    def _parse_response(self, content: str) -> tuple[str, str]:
        """Parse the response content into thinking and action."""
        import re
        
        # Try to find action JSON in the content
        json_match = re.search(r'\{[^}]*\}', content)
        if json_match:
            action_str = json_match.group()
            thinking = content.replace(action_str, "").strip()
            return thinking, action_str
        else:
            # If no JSON found, treat entire content as thinking
            return content, json.dumps({"_metadata": "finish", "message": content})
