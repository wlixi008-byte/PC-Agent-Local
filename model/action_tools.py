"""Action tools definition for FunctionGemma integration.

Converts PC Agent actions to FunctionGemma-compatible tool schemas.
"""

from typing import Any

# PC Agent 动作定义，转换为 FunctionGemma 兼容的工具 Schema
PC_AGENT_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "LaunchApp",
            "description": "打开应用程序。可以使用应用名称或完整路径。",
            "parameters": {
                "type": "object",
                "properties": {
                    "app": {
                        "type": "string",
                        "description": "应用程序名称或完整路径，如 'notepad' 或 'C:\\Program Files\\...\\app.exe'"
                    }
                },
                "required": ["app"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "CloseApp",
            "description": "关闭应用程序",
            "parameters": {
                "type": "object",
                "properties": {
                    "app": {
                        "type": "string",
                        "description": "应用程序名称，不包含.exe后缀"
                    }
                },
                "required": ["app"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "TypeText",
            "description": "在当前激活的窗口中输入文本",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "要输入的文本内容"
                    }
                },
                "required": ["text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "TypeInWindow",
            "description": "在指定标题的窗口中输入文本",
            "parameters": {
                "type": "object",
                "properties": {
                    "window_title": {
                        "type": "string",
                        "description": "窗口标题，支持部分匹配"
                    },
                    "text": {
                        "type": "string",
                        "description": "要输入的文本内容"
                    }
                },
                "required": ["window_title", "text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "OpenBrowser",
            "description": "打开浏览器",
            "parameters": {
                "type": "object",
                "properties": {
                    "browser": {
                        "type": "string",
                        "description": "浏览器类型：default, chrome, firefox 等",
                        "enum": ["default", "chrome", "firefox", "edge"]
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SearchBrowser",
            "description": "在浏览器中搜索内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "搜索关键词"
                    },
                    "browser": {
                        "type": "string",
                        "description": "浏览器类型（可选）"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "OpenURL",
            "description": "打开指定网页",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "完整的网页地址，如 https://www.baidu.com"
                    }
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Shutdown",
            "description": "关闭计算机",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Restart",
            "description": "重启计算机",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Sleep",
            "description": "使计算机进入睡眠状态",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SetBrightness",
            "description": "设置屏幕亮度",
            "parameters": {
                "type": "object",
                "properties": {
                    "brightness": {
                        "type": "integer",
                        "description": "亮度值，0-100之间的整数"
                    }
                },
                "required": ["brightness"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SetVolume",
            "description": "设置系统音量",
            "parameters": {
                "type": "object",
                "properties": {
                    "volume": {
                        "type": "integer",
                        "description": "音量值，0-100之间的整数"
                    }
                },
                "required": ["volume"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "MuteVolume",
            "description": "静音/取消静音系统音量",
            "parameters": {
                "type": "object",
                "properties": {
                    "mute": {
                        "type": "boolean",
                        "description": "True表示静音，False表示取消静音"
                    }
                },
                "required": ["mute"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "OpenFileExplorer",
            "description": "打开文件资源管理器",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "要打开的路径，默认为桌面"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "OpenFile",
            "description": "打开指定文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "文件的完整路径"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SearchFile",
            "description": "搜索文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_name": {
                        "type": "string",
                        "description": "要搜索的文件名，支持通配符如 *.txt"
                    },
                    "search_path": {
                        "type": "string",
                        "description": "搜索路径，默认为C盘"
                    },
                    "file_type": {
                        "type": "string",
                        "description": "文件类型过滤，如 *.pdf"
                    }
                },
                "required": ["file_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "CreateFile",
            "description": "创建新文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "文件的完整路径"
                    },
                    "content": {
                        "type": "string",
                        "description": "文件内容"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "DeleteFile",
            "description": "删除文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "文件的完整路径"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "CopyFile",
            "description": "复制文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "source": {
                        "type": "string",
                        "description": "源文件完整路径"
                    },
                    "destination": {
                        "type": "string",
                        "description": "目标文件完整路径"
                    }
                },
                "required": ["source", "destination"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "MoveFile",
            "description": "移动文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "source": {
                        "type": "string",
                        "description": "源文件完整路径"
                    },
                    "destination": {
                        "type": "string",
                        "description": "目标文件完整路径"
                    }
                },
                "required": ["source", "destination"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "OpenWeChat",
            "description": "打开微信应用",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SendWeChatMessage",
            "description": "发送微信消息",
            "parameters": {
                "type": "object",
                "properties": {
                    "contact": {
                        "type": "string",
                        "description": "联系人名称或昵称"
                    },
                    "message": {
                        "type": "string",
                        "description": "消息内容"
                    }
                },
                "required": ["contact", "message"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Wait",
            "description": "等待指定时间（用于等待应用程序加载）",
            "parameters": {
                "type": "object",
                "properties": {
                    "seconds": {
                        "type": "number",
                        "description": "等待时间，单位：秒"
                    }
                },
                "required": ["seconds"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ExecuteCommand",
            "description": "执行系统命令",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "要执行的命令"
                    }
                },
                "required": ["command"]
            }
        }
    },
    {
        "type": "function", 
        "function": {
            "name": "Screenshot",
            "description": "截取屏幕截图",
            "parameters": {
                "type": "object",
                "properties": {
                    "mode": {
                        "type": "string",
                        "description": "截图模式: full(全屏), active(活动窗口), region(区域)",
                        "enum": ["full", "active", "region"]
                    },
                    "save_path": {
                        "type": "string", 
                        "description": "保存路径（可选）"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Finish",
            "description": "任务完成，结束执行",
            "parameters": {
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "description": "完成消息"
                    }
                },
                "required": []
            }
        }
    }
]


def get_tool_names() -> list[str]:
    """获取所有可用工具的名称列表"""
    return [tool["function"]["name"] for tool in PC_AGENT_TOOLS]


def get_tool_by_name(name: str) -> dict | None:
    """根据名称获取工具定义"""
    for tool in PC_AGENT_TOOLS:
        if tool["function"]["name"] == name:
            return tool
    return None


def get_tools_summary() -> str:
    """获取所有工具的简要描述"""
    lines = []
    for tool in PC_AGENT_TOOLS:
        func = tool["function"]
        params = func["parameters"].get("properties", {})
        param_str = ", ".join(params.keys()) if params else "无参数"
        lines.append(f"- {func['name']}: {func['description']} (参数: {param_str})")
    return "\n".join(lines)
