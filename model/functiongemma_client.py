"""FunctionGemma local model client for PC Agent.

This module provides a local model client using the FunctionGemma-270m-it model
for function calling, replacing the OpenAI API-based approach.
"""

import json
import re
from dataclasses import dataclass, field
from typing import Any, Optional
import torch
from transformers import AutoProcessor, AutoModelForCausalLM

from .action_tools import PC_AGENT_TOOLS


@dataclass
class FunctionGemmaConfig:
    """Configuration for FunctionGemma client."""
    
    model_path: str = "google/functiongemma-270m-it"
    device: str = "auto"  # "auto", "cuda", "cpu"
    dtype: str = "auto"   # "auto", "float16", "bfloat16", "float32"
    max_new_tokens: int = 256
    temperature: float = 0.7
    do_sample: bool = True


@dataclass
class FunctionGemmaResponse:
    """Response from FunctionGemma model."""
    
    thinking: str
    action: str
    function_name: str = ""
    function_args: dict = field(default_factory=dict)
    raw_output: str = ""


class FunctionGemmaClient:
    """
    Local FunctionGemma model client for PC Agent.
    
    Uses the FunctionGemma-270m-it model to generate function calls
    for PC automation tasks.
    
    Example:
        >>> from model.functiongemma_client import FunctionGemmaClient, FunctionGemmaConfig
        >>> config = FunctionGemmaConfig(model_path="./functiongemma-270m-it")
        >>> client = FunctionGemmaClient(config)
        >>> response = client.generate("打开记事本")
        >>> print(response.function_name)  # "LaunchApp"
    """
    
    def __init__(self, config: FunctionGemmaConfig | None = None):
        self.config = config or FunctionGemmaConfig()
        
        # 处理模型路径：转为绝对路径以避免 huggingface_hub 将本地相对路径误判为 Repo ID
        import os
        if os.path.exists(self.config.model_path):
            self.config.model_path = os.path.abspath(self.config.model_path)
        
        print(f"[FunctionGemma] Loading model from: {self.config.model_path}")
        print(f"[FunctionGemma] Device: {self.config.device}, Dtype: {self.config.dtype}")
        
        # 确定设备
        if self.config.device == "auto":
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
        else:
            self.device = self.config.device
        
        # 确定数据类型
        if self.config.dtype == "auto":
            self.dtype = torch.bfloat16 if self.device == "cuda" else torch.float32
        elif self.config.dtype == "float16":
            self.dtype = torch.float16
        elif self.config.dtype == "bfloat16":
            self.dtype = torch.bfloat16
        else:
            self.dtype = torch.float32
        
        # 加载模型和处理器
        self.processor = AutoProcessor.from_pretrained(
            self.config.model_path,
            trust_remote_code=True
        )
        
        self.model = AutoModelForCausalLM.from_pretrained(
            self.config.model_path,
            torch_dtype=self.dtype,
            device_map=self.device if self.device != "cpu" else None,
            trust_remote_code=True
        )
        
        if self.device == "cpu":
            self.model = self.model.to(self.device)
        
        print(f"[FunctionGemma] Model loaded successfully on {self.device}")
    
    def generate(self, user_input: str, context: list[dict] | None = None) -> FunctionGemmaResponse:
        """
        Generate a function call response for the given user input.
        
        Args:
            user_input: The user's task description in natural language.
            context: Optional conversation context.
        
        Returns:
            FunctionGemmaResponse with the parsed function call.
        """
        # 构建消息
        messages = [
            {
                "role": "developer",
                "content": "你是一个PC自动化助手。根据用户的请求，选择并调用合适的函数来完成任务。"
            }
        ]
        
        # 添加上下文
        if context:
            for msg in context:
                messages.append(msg)
        
        # 添加用户输入
        messages.append({
            "role": "user",
            "content": user_input
        })
        
        # 应用聊天模板
        inputs = self.processor.apply_chat_template(
            messages,
            tools=PC_AGENT_TOOLS,
            add_generation_prompt=True,
            return_dict=True,
            return_tensors="pt"
        )
        
        # 移动到设备
        inputs = {k: v.to(self.model.device) for k, v in inputs.items()}
        
        # 生成
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=self.config.max_new_tokens,
                temperature=self.config.temperature,
                do_sample=self.config.do_sample,
                pad_token_id=self.processor.eos_token_id
            )
        
        # 解码输出
        generated_ids = outputs[0][len(inputs["input_ids"][0]):]
        raw_output = self.processor.decode(generated_ids, skip_special_tokens=True)
        
        # 解析函数调用
        return self._parse_function_call(raw_output)
    
    def _parse_function_call(self, output: str) -> FunctionGemmaResponse:
        """
        Parse the model output to extract function call information.
        
        FunctionGemma output format:
        <start_function_call>call:function_name{param1:<escape>value1<escape>,param2:<escape>value2<escape>}<end_function_call>
        """
        thinking = ""
        action_str = output
        function_name = ""
        function_args = {}
        
        # 尝试解析 FunctionGemma 格式
        # 格式: <start_function_call>call:function_name{...}<end_function_call>
        func_call_pattern = r'<start_function_call>call:(\w+)\{([^}]*)\}<end_function_call>'
        match = re.search(func_call_pattern, output)
        
        if match:
            function_name = match.group(1)
            args_str = match.group(2)
            
            # 解析参数
            # 格式: param:<escape>value<escape>,param2:<escape>value2<escape>
            if args_str:
                function_args = self._parse_args(args_str)
            
            # 提取思考过程（函数调用之前的文本）
            thinking = output[:match.start()].strip()
            
            # 构建 PC Agent 兼容的 action 格式
            action_dict = {
                "_metadata": "do",
                "action": function_name,
                **function_args
            }
            action_str = json.dumps(action_dict, ensure_ascii=False)
        
        else:
            # 如果没有匹配到函数调用格式，尝试解析 JSON
            json_match = re.search(r'\{[^}]+\}', output)
            if json_match:
                try:
                    action_dict = json.loads(json_match.group())
                    function_name = action_dict.get("action", action_dict.get("name", ""))
                    function_args = {k: v for k, v in action_dict.items() 
                                    if k not in ["_metadata", "action", "name"]}
                    action_str = json_match.group()
                    thinking = output[:json_match.start()].strip()
                except json.JSONDecodeError:
                    pass
            
            # 如果都没有，返回 Finish 动作
            if not function_name:
                function_name = "Finish"
                function_args = {"message": output}
                action_dict = {"_metadata": "finish", "message": output}
                action_str = json.dumps(action_dict, ensure_ascii=False)
                thinking = output
        
        return FunctionGemmaResponse(
            thinking=thinking,
            action=action_str,
            function_name=function_name,
            function_args=function_args,
            raw_output=output
        )
    
    def _parse_args(self, args_str: str) -> dict:
        """
        Parse FunctionGemma argument string format.
        
        Format: param:<escape>value<escape>,param2:<escape>value2<escape>
        """
        args = {}
        
        # 分割参数
        # 使用正则匹配 key:<escape>value<escape> 模式
        pattern = r'(\w+):<escape>([^<]*)<escape>'
        matches = re.findall(pattern, args_str)
        
        for key, value in matches:
            # 尝试转换类型
            if value.lower() == 'true':
                args[key] = True
            elif value.lower() == 'false':
                args[key] = False
            elif value.isdigit():
                args[key] = int(value)
            else:
                try:
                    args[key] = float(value)
                except ValueError:
                    args[key] = value
        
        return args
    
    def request(self, messages: list[dict]) -> "ModelResponse":
        """
        Compatible interface with the original ModelClient.
        
        This method provides backward compatibility with PC Agent's
        existing code that uses ModelClient.request().
        """
        # 从消息中提取用户输入
        user_messages = [m for m in messages if m.get("role") == "user"]
        if not user_messages:
            raise ValueError("No user message found in messages")
        
        # 获取最后一条用户消息
        last_user_msg = user_messages[-1]
        user_input = last_user_msg.get("content", "")
        if isinstance(user_input, list):
            # 处理多模态消息
            for item in user_input:
                if item.get("type") == "text":
                    user_input = item.get("text", "")
                    break
        
        # 构建上下文（排除最后一条用户消息）
        context = []
        for msg in messages[:-1]:
            if msg.get("role") in ["user", "assistant"]:
                content = msg.get("content", "")
                if isinstance(content, list):
                    for item in content:
                        if item.get("type") == "text":
                            content = item.get("text", "")
                            break
                context.append({"role": msg["role"], "content": content})
        
        # 生成响应
        response = self.generate(user_input, context if context else None)
        
        # 返回兼容格式
        from .client import ModelResponse
        return ModelResponse(
            thinking=response.thinking,
            action=response.action,
            raw_response={"function_name": response.function_name, "args": response.function_args}
        )
