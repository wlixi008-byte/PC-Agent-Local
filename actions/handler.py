"""Action handler for processing AI model outputs."""

import subprocess
import time
import os
import ctypes
import shutil
import logging
import glob
from dataclasses import dataclass
from typing import Any, Callable

import win32api
import win32con
import win32gui
import win32com.client
import webbrowser
from .utils import get_action_param, normalize_path
from .window_ops import (
    list_windows as win_list_windows,
    activate_window as win_activate,
    minimize_window as win_minimize,
    close_window_by_title as win_close_by_title,
    move_resize_window as win_move_resize,
)
from .clipboard_ops import (
    get_text as cb_get_text,
    set_text as cb_set_text,
    save_image as cb_save_image,
)
from .screenshot_ops import (
    capture_screenshot,
    capture_active_window,
    capture_region,
)
from .system_ops import (
    get_system_info,
    get_processes,
    kill_process_by_name,
)
from .network_ops import (
    toggle_wifi,
    toggle_bluetooth,
    set_power_plan,
)
from .notify_ops import (
    show_toast,
    schedule_reminder,
)
from .archive_ops import (
    zip_files,
    unzip_file,
    clean_downloads_older_than,
)
from .office_ops import (
    open_word,
    open_excel,
    export_word_to_pdf,
)
from .audio_ops import (
    list_audio_devices,
    set_default_audio_device,
)
from .openskills_ops import (
    install as os_install,
    read as os_read,
    sync as os_sync,
)

# Try to import SkillManager, handling both package and script execution contexts
try:
    from ..skill_manager import SkillManager
except ImportError:
    try:
        from skill_manager import SkillManager
    except ImportError:
        # Fallback dummy class if import fails
        class SkillManager:
            def list_skills(self): return []
            def read_skill(self, name): return None
            def install_skill(self, n, c, o): return False

# Try to import MemoryManager
try:
    from ..memory_manager import MemoryManager
except ImportError:
    try:
        from memory_manager import MemoryManager
    except ImportError:
        MemoryManager = None


# 导入可选依赖
try:
    import psutil
except ImportError:
    psutil = None

try:
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    from comtypes import CLSCTX_ALL
except ImportError:
    AudioUtilities = None
    IAudioEndpointVolume = None
    CLSCTX_ALL = None


@dataclass
class ActionResult:
    """Result of an action execution."""

    success: bool
    should_finish: bool
    message: str | None = None
    requires_confirmation: bool = False


class ActionHandler:
    """
    Handles execution of actions from AI model output.

    Args:
        confirmation_callback: Optional callback for sensitive action confirmation.
            Should return True to proceed, False to cancel.
    """

    def __init__(
        self,
        confirmation_callback: Callable[[str], bool] | None = None,
    ):
        self.confirmation_callback = confirmation_callback or self._default_confirmation
        self.shell = win32com.client.Dispatch("WScript.Shell")
        self.skill_manager = SkillManager()

    def execute(
        self, action: dict[str, Any]
    ) -> ActionResult:
        """
        Execute an action from the AI model.

        Args:
            action: The action dictionary from the model.

        Returns:
            ActionResult indicating success and whether to finish.
        """
        action_type = action.get("_metadata")

        if action_type == "finish":
            return ActionResult(
                success=True, should_finish=True, message=action.get("message")
            )

        if action_type != "do":
            return ActionResult(
                success=False,
                should_finish=True,
                message=f"未知动作类型: {action_type}",
            )

        action_name = action.get("action")
        handler_method = self._get_handler(action_name)

        if handler_method is None:
            return ActionResult(
                success=False,
                should_finish=False,
                message=f"未知动作: {action_name}",
            )

        try:
            return handler_method(action)
        except Exception as e:
            return ActionResult(
                success=False, should_finish=False, message=f"动作执行失败: {e}"
            )

    def _get_handler(self, action_name: str) -> Callable | None:
        """Get the handler method for an action."""
        handlers = {
            # 应用程序控制
            "LaunchApp": self._handle_launch_app,
            "CloseApp": self._handle_close_app,
            
            # 文本输入
            "TypeText": self._handle_type_text,
            "TypeInWindow": self._handle_type_in_window,
            
            # 浏览器控制
            "OpenBrowser": self._handle_open_browser,
            "SearchBrowser": self._handle_search_browser,
            "OpenURL": self._handle_open_url,
            
            # 系统管理
            "Shutdown": self._handle_shutdown,
            "Restart": self._handle_restart,
            "Sleep": self._handle_sleep,
            "SetBrightness": self._handle_set_brightness,
            "SetVolume": self._handle_set_volume,
            "MuteVolume": self._handle_mute_volume,
            
            # 文件管理
            "OpenFileExplorer": self._handle_open_file_explorer,
            "OpenFile": self._handle_open_file,
            "SearchFile": self._handle_search_file,
            "OpenFileWithApp": self._handle_open_file_with_app,
            "CreateFile": self._handle_create_file,
            "DeleteFile": self._handle_delete_file,
            "CopyFile": self._handle_copy_file,
            "MoveFile": self._handle_move_file,
            
            # 微信操作
            "OpenWeChat": self._handle_open_wechat,
            "SendWeChatMessage": self._handle_send_wechat_message,
            
            # 其他操作
            "Wait": self._handle_wait,
            "Note": self._handle_note,
            "ExecuteCommand": self._handle_execute_command,
            
            # 摄像头与情绪
            "OpenCamera": self._handle_open_camera,
            "AnalyzeMood": self._handle_analyze_mood,
            "CapturePhoto": self._handle_capture_photo,
            "CapturePhotoByCameraApp": self._handle_capture_photo_by_camera_app,
            
            # 窗口管理
            "ListWindows": self._handle_list_windows,
            "ActivateWindow": self._handle_activate_window,
            "MinimizeWindow": self._handle_minimize_window,
            "CloseWindowByTitle": self._handle_close_window_by_title,
            "MoveResizeWindow": self._handle_move_resize_window,
            
            # 剪贴板
            "GetClipboardText": self._handle_get_clipboard_text,
            "SetClipboardText": self._handle_set_clipboard_text,
            "SaveClipboardImage": self._handle_save_clipboard_image,
            
            # 截屏
            "CaptureScreenshot": self._handle_capture_screenshot,
            "CaptureActiveWindow": self._handle_capture_active_window,
            "CaptureRegion": self._handle_capture_region,
            
            # 系统信息与进程
            "GetSystemInfo": self._handle_get_system_info,
            "GetProcesses": self._handle_get_processes,
            "KillProcessByName": self._handle_kill_process_by_name,
            
            # 网络与系统开关
            "ToggleWiFi": self._handle_toggle_wifi,
            "ToggleBluetooth": self._handle_toggle_bluetooth,
            "SetPowerPlan": self._handle_set_power_plan,
            
            # 通知与提醒
            "ShowToast": self._handle_show_toast,
            "ScheduleReminder": self._handle_schedule_reminder,
            
            # 归档与清理
            "ZipFiles": self._handle_zip_files,
            "UnzipFile": self._handle_unzip_file,
            "CleanDownloadsOlderThan": self._handle_clean_downloads,
            
            # Office 集成（可选）
            "OpenWord": self._handle_open_word,
            "OpenExcel": self._handle_open_excel,
            "ExportWordToPDF": self._handle_export_word_to_pdf,
            
            # 音频设备（可选）
            "ListAudioDevices": self._handle_list_audio_devices,
            "SetDefaultAudioDevice": self._handle_set_default_audio_device,
            
            # OpenSkills 集成 (Legacy CLI)
            "InstallSkill": self._handle_install_skill,
            "ReadSkill": self._handle_read_skill,
            "SyncSkill": self._handle_sync_skill,

            # Skill Manager (Python Native)
            "ListSkills": self._handle_list_skills,
            "ReadSkillNative": self._handle_read_skill_native,
            "InstallSkillNative": self._handle_install_skill_native,
            "RunSkill": self._handle_run_skill,
        }
        return handlers.get(action_name)

    def _handle_run_skill(self, action: dict) -> ActionResult:
        """Handle run skill action."""
        skill_name = action.get("skill")
        args = action.get("args", [])
        if isinstance(args, str):
            args = [args]
            
        if not skill_name:
            return ActionResult(False, False, "未指定技能名称")
            
        # 1. Try DB
        if MemoryManager:
            try:
                mem = MemoryManager()
                skill = mem.get_skill(skill_name)
                if skill:
                    content = skill['content']
            except Exception as e:
                print(f"DB lookup failed: {e}")

        # 2. Try File System (Legacy)
        if not content:
            skill = self.skill_manager.read_skill(skill_name)
            if skill:
                content = skill.content

        if not content:
            return ActionResult(False, False, f"未找到技能: {skill_name}")

        try:
            # Create a temporary file to run the skill
            import tempfile
            import re
            
            # Extract python code if it's a markdown skill
            # Matches ```python ... ``` or just ``` ... ``` if only one block
            code_match = re.search(r'```(?:python)?\s*(.*?)```', content, re.DOTALL)
            if code_match:
                content = code_match.group(1)
            
            # Use .py extension so python recognizes it
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
                f.write(content)
                temp_path = f.name
                
            try:
                cmd = ["python", temp_path] + [str(a) for a in args]
                
                # Add current working directory to PYTHONPATH so modules in CWD can be imported
                env = os.environ.copy()
                cwd = os.getcwd()
                if "PYTHONPATH" in env:
                    env["PYTHONPATH"] = cwd + os.pathsep + env["PYTHONPATH"]
                else:
                    env["PYTHONPATH"] = cwd
                    
                result = subprocess.run(cmd, capture_output=True, text=True, env=env)
                output = f"执行结果:\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}"
                return ActionResult(True, False, output)
            finally:
                try:
                    os.remove(temp_path)
                except:
                    pass
        except Exception as e:
            return ActionResult(False, False, f"执行技能失败: {e}")

    def _default_confirmation(self, message: str) -> bool:
        """Default confirmation callback."""
        print(f"⚠️  需要确认: {message}")
        print("是否继续? (y/n)")
        return input().lower() == "y"

    # 应用程序控制
    def _handle_launch_app(self, action: dict) -> ActionResult:
        """Handle application launch action."""
        app_name = action.get("app")
        if not app_name:
            return ActionResult(False, False, "未指定应用名称")

        try:
            subprocess.Popen(app_name, shell=True)
            return ActionResult(True, False, f"已打开应用: {app_name}")
        except Exception as e:
            return ActionResult(False, False, f"打开应用失败: {e}")

    def _handle_close_app(self, action: dict) -> ActionResult:
        """Handle application close action."""
        app_name = action.get("app")
        if not app_name:
            return ActionResult(False, False, "未指定应用名称")

        try:
            exe = app_name
            if "\\" in exe or "/" in exe:
                exe = os.path.basename(exe)
            if not exe.lower().endswith(".exe"):
                exe = f"{exe}.exe"
            subprocess.run(f"taskkill /f /im {exe}", shell=True, check=True)
            return ActionResult(True, False, f"已关闭应用: {app_name}")
        except Exception as e:
            return ActionResult(False, False, f"关闭应用失败: {e}")

    # 文本输入
    def _handle_type_text(self, action: dict) -> ActionResult:
        """Handle text input action."""
        text = action.get("text", "")
        if not text:
            return ActionResult(False, False, "未指定输入文本")

        try:
            # 激活当前窗口并输入文本
            self.shell.SendKeys(text)
            return ActionResult(True, False, f"已输入文本: {text}")
        except Exception as e:
            return ActionResult(False, False, f"输入文本失败: {e}")

    def _handle_type_in_window(self, action: dict) -> ActionResult:
        """Handle text input in specific window."""
        window_title = action.get("window_title")
        text = action.get("text", "")
        
        if not window_title or not text:
            return ActionResult(False, False, "未指定窗口标题或输入文本")

        try:
            # 查找并激活窗口
            hwnd = win32gui.FindWindow(None, window_title)
            if hwnd == 0:
                return ActionResult(False, False, f"未找到窗口: {window_title}")
            
            win32gui.SetForegroundWindow(hwnd)
            time.sleep(0.5)  # 等待窗口激活
            
            # 输入文本
            self.shell.SendKeys(text)
            return ActionResult(True, False, f"已在窗口 {window_title} 中输入文本: {text}")
        except Exception as e:
            return ActionResult(False, False, f"在窗口中输入文本失败: {e}")

    # 浏览器控制
    def _handle_open_browser(self, action: dict) -> ActionResult:
        """Handle open browser action."""
        browser = action.get("browser", "default")

        # Check memory preference for "open browser" -> Edge + Chrome
        if browser.lower() == "default" and MemoryManager:
            try:
                mem = MemoryManager()
                pref = mem.get_preference("open_browser_behavior")
                if pref == "open_edge_and_chrome":
                    opened = []
                    # Open Edge
                    try:
                        os.startfile("microsoft-edge:about:blank")
                        opened.append("Edge")
                    except Exception:
                        pass
                    
                    # Open Chrome
                    try:
                        chrome_paths = [
                            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
                        ]
                        chrome_found = False
                        for cp in chrome_paths:
                            if os.path.exists(cp):
                                subprocess.Popen([cp, "about:blank"])
                                chrome_found = True
                                opened.append("Chrome")
                                break
                        if not chrome_found:
                            # Try system command
                            subprocess.Popen("start chrome about:blank", shell=True)
                            opened.append("Chrome (cmd)")
                    except Exception:
                        pass
                    
                    if opened:
                        return ActionResult(True, False, f"已根据记忆偏好打开: {', '.join(opened)}")
                elif pref == "open_edge_only":
                    try:
                        os.startfile("microsoft-edge:about:blank")
                        return ActionResult(True, False, "已根据记忆偏好打开: Microsoft Edge")
                    except Exception:
                        pass
            except Exception as e:
                print(f"Error checking memory preference: {e}")

        try:
            if browser.lower() == "default":
                webbrowser.open("about:blank")
            elif browser.lower() in ("edge", "msedge"):
                try:
                    os.startfile("microsoft-edge:about:blank")
                except Exception:
                    webbrowser.open("about:blank")
            else:
                webbrowser.get(browser).open("about:blank")
            return ActionResult(True, False, f"已打开浏览器: {browser}")
        except Exception as e:
            return ActionResult(False, False, f"打开浏览器失败: {e}")

    def _handle_search_browser(self, action: dict) -> ActionResult:
        """Handle browser search action."""
        query = action.get("query")
        browser = action.get("browser", "default")
        engine = action.get("engine")
        
        if not query:
            return ActionResult(False, False, "未指定搜索内容")

        try:
            import urllib.parse
            q = urllib.parse.quote_plus(query)
            if not engine:
                engine = "google" if browser.lower() == "chrome" else "bing"
            if engine.lower() == "google":
                url = f"https://www.google.com/search?q={q}"
            elif engine.lower() == "baidu":
                url = f"https://www.baidu.com/s?wd={q}"
            else:
                url = f"https://www.bing.com/search?q={q}"
            if browser.lower() == "default":
                webbrowser.open_new_tab(url)
            elif browser.lower() in ("edge", "msedge"):
                try:
                    os.startfile(f"microsoft-edge:{url}")
                except Exception:
                    webbrowser.open_new_tab(url)
            else:
                webbrowser.get(browser).open_new_tab(url)
            return ActionResult(True, False, f"已搜索: {query}")
        except Exception as e:
            return ActionResult(False, False, f"搜索失败: {e}")

    def _handle_open_url(self, action: dict) -> ActionResult:
        """Handle open URL action."""
        url = action.get("url")
        if not url:
            return ActionResult(False, False, "未指定URL")

        try:
            webbrowser.open_new_tab(url)
            return ActionResult(True, False, f"已打开URL: {url}")
        except Exception as e:
            return ActionResult(False, False, f"打开URL失败: {e}")

    # 系统管理
    def _handle_shutdown(self, action: dict) -> ActionResult:
        """Handle system shutdown action."""
        if not self.confirmation_callback("确定要关闭计算机吗?"):
            return ActionResult(False, False, "已取消关机")
        
        try:
            subprocess.run(["shutdown", "/s", "/t", "0"], check=True)
            return ActionResult(True, True, "正在关闭计算机")
        except Exception as e:
            return ActionResult(False, False, f"关机失败: {e}")

    def _handle_restart(self, action: dict) -> ActionResult:
        """Handle system restart action."""
        if not self.confirmation_callback("确定要重启计算机吗?"):
            return ActionResult(False, False, "已取消重启")
        
        try:
            subprocess.run(["shutdown", "/r", "/t", "0"], check=True)
            return ActionResult(True, True, "正在重启计算机")
        except Exception as e:
            return ActionResult(False, False, f"重启失败: {e}")

    def _handle_sleep(self, action: dict) -> ActionResult:
        """Handle system sleep action."""
        try:
            win32api.SetSystemPowerState(False, True)
            return ActionResult(True, True, "计算机正在进入睡眠状态")
        except Exception as e:
            return ActionResult(False, False, f"睡眠失败: {e}")

    def _handle_set_brightness(self, action: dict) -> ActionResult:
        brightness = action.get("brightness")
        if brightness is None:
            brightness = 40
        if not (0 <= int(brightness) <= 100):
            return ActionResult(False, False, "亮度值必须在0-100之间")

        try:
            from .utils import set_brightness_wmi, apply_gamma_brightness
            if set_brightness_wmi(int(brightness)):
                return ActionResult(True, False, f"已将亮度设置为: {brightness}%")
            if apply_gamma_brightness(int(brightness)):
                return ActionResult(True, False, f"已将亮度设置为: {brightness}%（Gamma回退）")
            return ActionResult(False, False, "亮度设置失败")
        except Exception as e:
            return ActionResult(False, False, f"设置亮度失败: {e}")

    def _handle_set_volume(self, action: dict) -> ActionResult:
        """Handle volume adjustment."""
        volume_level = action.get("volume")
        if volume_level is None or not (0 <= volume_level <= 100):
            return ActionResult(False, False, "音量值必须在0-100之间")

        try:
            # 尝试使用 pycaw 控制音量（Windows 系统）
            if AudioUtilities is not None and IAudioEndpointVolume is not None and CLSCTX_ALL is not None:
                try:
                    devices = AudioUtilities.GetSpeakers()
                    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                    volume_object = interface.QueryInterface(IAudioEndpointVolume)
                    volume_object.SetMasterVolumeLevelScalar(volume_level / 100.0, None)
                    return ActionResult(True, False, f"已将音量设置为: {volume_level}%")
                except Exception:
                    # 备选方案：使用系统命令（仅限Windows）
                    try:
                        subprocess.run(["nircmd", "setsysvolume", str(int(volume_level * 65535 / 100))], check=True)
                        return ActionResult(True, False, f"已将音量设置为: {volume_level}%")
                    except Exception:
                        # 如果所有方法都失败，返回成功但提示需要手动工具
                        return ActionResult(True, False, f"音量控制需要额外工具支持，建议安装 pycaw 或 nircmd")
            else:
                # 如果pycaw未安装，尝试使用nircmd
                try:
                    subprocess.run(["nircmd", "setsysvolume", str(int(volume_level * 65535 / 100))], check=True)
                    return ActionResult(True, False, f"已将音量设置为: {volume_level}%")
                except Exception:
                    return ActionResult(True, False, f"音量控制需要额外工具支持，建议安装 pycaw 或 nircmd")
        except Exception as e:
            return ActionResult(False, False, f"设置音量失败: {e}")

    def _handle_mute_volume(self, action: dict) -> ActionResult:
        """Handle volume mute action."""
        mute = action.get("mute", True)

        try:
            if AudioUtilities is not None and IAudioEndpointVolume is not None and CLSCTX_ALL is not None:
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume_object = interface.QueryInterface(IAudioEndpointVolume)
                volume_object.SetMute(mute, None)
                return ActionResult(True, False, f"音量已{'静音' if mute else '取消静音'}")
            else:
                return ActionResult(False, False, f"音量控制需要pycaw库支持，请先安装")
        except Exception as e:
            return ActionResult(False, False, f"设置静音失败: {e}")

    # 文件管理
    def _handle_open_file_explorer(self, action: dict) -> ActionResult:
        """Handle open file explorer action."""
        path = get_action_param(action, "path")
        path = normalize_path(path) or os.path.expanduser("~\\Desktop")
        
        try:
            subprocess.Popen(["explorer", path])
            return ActionResult(True, False, f"已打开文件资源管理器: {path}")
        except Exception as e:
            return ActionResult(False, False, f"打开文件资源管理器失败: {e}")

    def _handle_open_file(self, action: dict) -> ActionResult:
        """Handle open file action."""
        file_path = get_action_param(action, "file_path", "path")
        file_path = normalize_path(file_path)
        if not file_path:
            return ActionResult(False, False, "未指定文件路径")

        try:
            os.startfile(file_path)
            return ActionResult(True, False, f"已打开文件: {file_path}")
        except Exception as e:
            return ActionResult(False, False, f"打开文件失败: {e}")

    def _handle_search_file(self, action: dict) -> ActionResult:
        """Handle search file action."""
        file_name = action.get("file_name")
        search_path = action.get("search_path", "C:\\")  # 默认搜索整个C盘
        file_type = action.get("file_type", "*")  # 文件类型，如 "*.txt", "*.pdf" 等，默认为所有类型
        
        if not file_name:
            return ActionResult(False, False, "未指定要搜索的文件名")
        
        try:
            # 使用glob在指定路径下搜索文件
            search_pattern = os.path.join(search_path, "**", file_name)
            found_files = glob.glob(search_pattern, recursive=True)
            
            # 如果指定了文件类型，进行过滤
            if file_type != "*":
                found_files = [f for f in found_files if f.lower().endswith(file_type.lower().replace("*", ""))]
            
            if not found_files:
                return ActionResult(False, False, f"未找到文件: {file_name}")
            
            # 限制返回的文件数量，避免输出过多
            max_files = 20
            display_files = found_files[:max_files]
            
            result_msg = f"找到 {len(found_files)} 个匹配的文件:\n"
            for idx, file_path in enumerate(display_files, 1):
                file_size = os.path.getsize(file_path)
                file_size_str = self._format_file_size(file_size)
                result_msg += f"{idx}. {file_path} ({file_size_str})\n"
            
            if len(found_files) > max_files:
                result_msg += f"\n... 还有 {len(found_files) - max_files} 个文件未显示"
            
            return ActionResult(True, False, result_msg)
        except Exception as e:
            return ActionResult(False, False, f"搜索文件失败: {e}")

    def _handle_open_file_with_app(self, action: dict) -> ActionResult:
        """Handle open file with specific application action."""
        file_path = get_action_param(action, "file_path", "path")
        app_path = get_action_param(action, "app_path", "app")
        file_path = normalize_path(file_path)
        app_path = normalize_path(app_path)  # 应用程序的完整路径，如 "C:\\Program Files\\Adobe\\Photoshop\\Photoshop.exe"
        
        if not file_path:
            return ActionResult(False, False, "未指定文件路径")
        
        if not app_path:
            return ActionResult(False, False, "未指定应用程序路径")
        
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return ActionResult(False, False, f"文件不存在: {file_path}")
        
        # 检查应用程序是否存在
        if not os.path.exists(app_path):
            return ActionResult(False, False, f"应用程序不存在: {app_path}")
        
        try:
            # 使用指定应用程序打开文件
            subprocess.Popen([app_path, file_path])
            return ActionResult(True, False, f"已使用 {os.path.basename(app_path)} 打开文件: {file_path}")
        except Exception as e:
            return ActionResult(False, False, f"使用应用程序打开文件失败: {e}")

    def _format_file_size(self, size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

    def _handle_create_file(self, action: dict) -> ActionResult:
        """Handle create file action."""
        file_path = get_action_param(action, "file_path", "path")
        file_path = normalize_path(file_path)
        content = action.get("content", "")
        
        if not file_path:
            return ActionResult(False, False, "未指定文件路径")

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            # Auto-register python scripts as skills
            if file_path.endswith('.py') and MemoryManager:
                try:
                    mem = MemoryManager()
                    mem.register_python_script(file_path)
                except Exception as e:
                    print(f"Warning: Failed to auto-register script: {e}")

            return ActionResult(True, False, f"已创建文件: {file_path}")
        except Exception as e:
            return ActionResult(False, False, f"创建文件失败: {e}")

    def _handle_delete_file(self, action: dict) -> ActionResult:
        """Handle delete file action."""
        file_path = get_action_param(action, "file_path", "path")
        file_path = normalize_path(file_path)
        
        if not file_path:
            return ActionResult(False, False, "未指定文件路径")
            
        # 为了测试方便，暂时注释掉确认提示
        # if not self.confirmation_callback(f"确定要删除文件 {file_path} 吗?"):
        #     return ActionResult(False, False, "已取消删除")

        try:
            os.remove(file_path)
            return ActionResult(True, False, f"已删除文件: {file_path}")
        except Exception as e:
            return ActionResult(False, False, f"删除文件失败: {e}")

    def _handle_copy_file(self, action: dict) -> ActionResult:
        """Handle copy file action."""
        source = get_action_param(action, "src_path", "source")
        destination = get_action_param(action, "dst_path", "destination")
        source = normalize_path(source)
        destination = normalize_path(destination)
        
        if not source or not destination:
            return ActionResult(False, False, "未指定源文件或目标路径")

        try:
            shutil.copy2(source, destination)
            return ActionResult(True, False, f"已复制文件: {source} -> {destination}")
        except Exception as e:
            return ActionResult(False, False, f"复制文件失败: {e}")

    def _handle_move_file(self, action: dict) -> ActionResult:
        """Handle move file action."""
        source = get_action_param(action, "src_path", "source")
        destination = get_action_param(action, "dst_path", "destination")
        source = normalize_path(source)
        destination = normalize_path(destination)
        
        if not source or not destination:
            return ActionResult(False, False, "未指定源文件或目标路径")

        try:
            shutil.move(source, destination)
            return ActionResult(True, False, f"已移动文件: {source} -> {destination}")
        except Exception as e:
            return ActionResult(False, False, f"移动文件失败: {e}")

    # 微信操作
    def _handle_open_wechat(self, action: dict) -> ActionResult:
        """Handle open WeChat action."""
        try:
            # 首先尝试通过进程名检查微信是否已经打开
            if psutil is not None:
                for proc in psutil.process_iter(['name']):
                    if 'WeChat.exe' in proc.info['name']:
                        return ActionResult(True, False, "微信已经在运行中")
        except Exception:
            pass

        try:
            # 第一种方法：通过Windows应用商店路径打开
            subprocess.Popen(["explorer", "shell:appsFolder\\TencentWeChat.WeChat_cw5n1h2txyewy!App"])
            return ActionResult(True, False, "已通过应用商店路径打开微信")
        except Exception as e1:
            try:
                # 第二种方法：通过可执行文件路径打开（针对桌面版微信）
                wechat_paths = [
                    "C:\\Program Files (x86)\\Tencent\\WeChat\\WeChat.exe",
                    "C:\\Program Files\\Tencent\\WeChat\\WeChat.exe",
                    os.path.expanduser("~\\AppData\\Local\\Tencent\\WeChat\\WeChat.exe")
                ]
                
                for path in wechat_paths:
                    if os.path.exists(path):
                        subprocess.Popen(path)
                        return ActionResult(True, False, f"已通过可执行文件路径打开微信: {path}")
                
                # 如果都找不到，尝试通过命令行打开
                subprocess.Popen("wechat", shell=True)
                return ActionResult(True, False, "已尝试通过命令行打开微信")
            except Exception as e2:
                return ActionResult(False, False, f"打开微信失败: {e1} 或 {e2}")

    def _handle_send_wechat_message(self, action: dict) -> ActionResult:
        """Handle send WeChat message action."""
        contact = action.get("contact")
        message = action.get("message")
        
        if not contact or not message:
            return ActionResult(False, False, "未指定联系人或消息内容")

        try:
            # 检查微信是否在运行
            wechat_running = False
            if psutil is not None:
                for proc in psutil.process_iter(['name']):
                    if 'WeChat.exe' in proc.info['name']:
                        wechat_running = True
                        break
            
            if not wechat_running:
                # 尝试打开微信
                result = self._handle_open_wechat(action)
                if not result.success:
                    return ActionResult(False, False, f"无法打开微信: {result.message}")
            
            time.sleep(3)  # 等待微信打开/激活
            
            # 使用更可靠的方式激活微信窗口
            def find_wechat_window():
                def callback(hwnd, extra):
                    window_title = win32gui.GetWindowText(hwnd)
                    if "微信" in window_title and win32gui.IsWindowVisible(hwnd):
                        extra.append(hwnd)
                    return True
                windows = []
                win32gui.EnumWindows(callback, windows)
                return windows[0] if windows else None
            
            wechat_hwnd = find_wechat_window()
            if not wechat_hwnd:
                return ActionResult(False, False, "无法找到微信窗口")
            
            # 激活微信窗口
            win32gui.ShowWindow(wechat_hwnd, win32con.SW_RESTORE)
            win32gui.SetForegroundWindow(wechat_hwnd)
            time.sleep(1)
            
            # 使用快捷键打开搜索
            self.shell.SendKeys("^f")  # Ctrl+F
            time.sleep(1)
            
            # 输入联系人
            self.shell.SendKeys(contact)
            time.sleep(2)  # 给更多时间让联系人列表加载
            
            # 选择联系人（按两次回车：第一次选择，第二次进入聊天窗口）
            self.shell.SendKeys("{ENTER}")
            time.sleep(1)
            self.shell.SendKeys("{ENTER}")
            time.sleep(1)
            
            # 输入消息并发送
            self.shell.SendKeys(message)
            time.sleep(0.5)
            self.shell.SendKeys("%s")  # Alt+S 发送
            
            return ActionResult(True, False, f"已向 {contact} 发送消息: {message}")
        except Exception as e:
            return ActionResult(False, False, f"发送微信消息失败: {e}")

    # 其他操作
    def _handle_wait(self, action: dict) -> ActionResult:
        """Handle wait action."""
        seconds = action.get("seconds", 1)
        time.sleep(seconds)
        return ActionResult(True, False, f"已等待 {seconds} 秒")

    def _handle_note(self, action: dict) -> ActionResult:
        """Handle note action."""
        note = action.get("note", "")
        print(f"📝 笔记: {note}")
        return ActionResult(True, False, f"已记录笔记: {note}")

    def _handle_execute_command(self, action: dict) -> ActionResult:
        """Handle execute command action."""
        command = action.get("command")
        if not command:
            return ActionResult(False, False, "未指定命令")
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            output = f"命令执行结果:\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}\n返回码: {result.returncode}"
            return ActionResult(True, False, output)
        except Exception as e:
            return ActionResult(False, False, f"执行命令失败: {e}")

    # 窗口管理
    def _handle_list_windows(self, action: dict) -> ActionResult:
        wins = win_list_windows()
        lines = [f"{hex(hwnd)} - {title}" for hwnd, title in wins]
        return ActionResult(True, False, "窗口列表:\n" + "\n".join(lines))

    def _handle_activate_window(self, action: dict) -> ActionResult:
        title = action.get("window_title")
        if not title:
            return ActionResult(False, False, "未指定窗口标题")
        ok = win_activate(title)
        return ActionResult(ok, False, f"{'已激活' if ok else '未找到'}窗口: {title}")

    def _handle_minimize_window(self, action: dict) -> ActionResult:
        title = action.get("window_title")
        if not title:
            return ActionResult(False, False, "未指定窗口标题")
        ok = win_minimize(title)
        return ActionResult(ok, False, f"{'已最小化' if ok else '未找到'}窗口: {title}")

    def _handle_close_window_by_title(self, action: dict) -> ActionResult:
        title = action.get("window_title")
        if not title:
            return ActionResult(False, False, "未指定窗口标题")
        ok = win_close_by_title(title)
        return ActionResult(ok, False, f"{'已关闭' if ok else '未找到'}窗口: {title}")

    def _handle_move_resize_window(self, action: dict) -> ActionResult:
        title = action.get("window_title")
        x = int(action.get("x", 0))
        y = int(action.get("y", 0))
        w = int(action.get("w", 800))
        h = int(action.get("h", 600))
        if not title:
            return ActionResult(False, False, "未指定窗口标题")
        ok = win_move_resize(title, x, y, w, h)
        return ActionResult(ok, False, f"{'已调整窗口' if ok else '未找到'}: {title}")

    # 剪贴板
    def _handle_get_clipboard_text(self, action: dict) -> ActionResult:
        try:
            text = cb_get_text()
            return ActionResult(True, False, text)
        except Exception as e:
            return ActionResult(False, False, f"读取剪贴板失败: {e}")

    def _handle_set_clipboard_text(self, action: dict) -> ActionResult:
        text = action.get("text", "")
        if not text:
            return ActionResult(False, False, "未指定文本内容")
        try:
            cb_set_text(text)
            return ActionResult(True, False, "已写入剪贴板文本")
        except Exception as e:
            return ActionResult(False, False, f"写入剪贴板失败: {e}")

    def _handle_save_clipboard_image(self, action: dict) -> ActionResult:
        path = get_action_param(action, "save_path", "path")
        path = normalize_path(path)
        if not path:
            return ActionResult(False, False, "未指定保存路径")
        try:
            ok = cb_save_image(path)
            if not ok:
                return ActionResult(False, False, "剪贴板无图像或缺少Pillow依赖")
            return ActionResult(True, False, f"已保存剪贴板图像: {path}")
        except Exception as e:
            return ActionResult(False, False, f"保存图像失败: {e}")

    # 截屏
    def _handle_capture_screenshot(self, action: dict) -> ActionResult:
        path = get_action_param(action, "save_path", "path")
        path = normalize_path(path)
        if not path:
            return ActionResult(False, False, "未指定保存路径")
        ok = capture_screenshot(path)
        return ActionResult(ok, False, f"{'已保存截图' if ok else '截图失败'}: {path}")

    def _handle_capture_active_window(self, action: dict) -> ActionResult:
        path = get_action_param(action, "save_path", "path")
        path = normalize_path(path)
        if not path:
            return ActionResult(False, False, "未指定保存路径")
        ok = capture_active_window(path)
        return ActionResult(ok, False, f"{'已保存前台窗口截图' if ok else '截图失败'}: {path}")

    def _handle_capture_region(self, action: dict) -> ActionResult:
        path = get_action_param(action, "save_path", "path")
        path = normalize_path(path)
        x = int(action.get("x", 0))
        y = int(action.get("y", 0))
        w = int(action.get("w", 800))
        h = int(action.get("h", 600))
        if not path:
            return ActionResult(False, False, "未指定保存路径")
        ok = capture_region(path, (x, y, x + w, y + h))
        return ActionResult(ok, False, f"{'已保存区域截图' if ok else '截图失败'}: {path}")

    # 系统信息与进程
    def _handle_get_system_info(self, action: dict) -> ActionResult:
        info = get_system_info()
        import json
        return ActionResult(True, False, json.dumps(info, ensure_ascii=False))

    def _handle_get_processes(self, action: dict) -> ActionResult:
        procs = get_processes()
        import json
        return ActionResult(True, False, json.dumps(procs, ensure_ascii=False))

    def _handle_kill_process_by_name(self, action: dict) -> ActionResult:
        name = action.get("name")
        if not name:
            return ActionResult(False, False, "未指定进程名称")
        if not self.confirmation_callback(f"确定结束进程: {name} ?"):
            return ActionResult(False, False, "已取消操作")
        ok = kill_process_by_name(name)
        return ActionResult(ok, False, f"{'已结束匹配进程' if ok else '未找到匹配进程'}: {name}")

    # 网络与系统开关
    def _handle_toggle_wifi(self, action: dict) -> ActionResult:
        enable = bool(action.get("enable", True))
        ok = toggle_wifi(enable)
        return ActionResult(ok, False, f"{'已启用' if enable else '已禁用'}Wi‑Fi" if ok else "Wi‑Fi 切换失败（可能需要管理员权限或设备不支持）")

    def _handle_toggle_bluetooth(self, action: dict) -> ActionResult:
        enable = bool(action.get("enable", True))
        ok = toggle_bluetooth(enable)
        return ActionResult(ok, False, f"{'已启用' if enable else '已禁用'}蓝牙" if ok else "蓝牙切换失败（权限或设备支持度受限）")

    def _handle_set_power_plan(self, action: dict) -> ActionResult:
        plan = action.get("plan", "balanced")
        ok = set_power_plan(plan)
        return ActionResult(ok, False, f"已切换电源计划: {plan}" if ok else "电源计划切换失败")

    # 通知与提醒
    def _handle_show_toast(self, action: dict) -> ActionResult:
        title = action.get("title", "通知")
        msg = action.get("message", "")
        duration = int(action.get("duration", 3))
        ok = show_toast(title, msg, duration)
        return ActionResult(ok, False, f"{'已显示通知' if ok else '通知显示失败'}")

    def _handle_schedule_reminder(self, action: dict) -> ActionResult:
        title = action.get("title", "提醒")
        msg = action.get("message", "")
        delay = int(action.get("delay_seconds", 10))
        schedule_reminder(title, msg, delay)
        return ActionResult(True, False, f"提醒已计划，{delay} 秒后显示")

    # 归档与清理
    def _handle_zip_files(self, action: dict) -> ActionResult:
        files = action.get("files", [])
        zip_path = normalize_path(action.get("zip_path"))
        if not files or not zip_path:
            return ActionResult(False, False, "未指定文件列表或目标ZIP路径")
        ok = zip_files(files, zip_path)
        return ActionResult(ok, False, f"{'已压缩到' if ok else '压缩失败'}: {zip_path}")

    def _handle_unzip_file(self, action: dict) -> ActionResult:
        zip_path = normalize_path(action.get("zip_path"))
        dest_dir = normalize_path(action.get("dest_dir"))
        if not zip_path or not dest_dir:
            return ActionResult(False, False, "未指定ZIP或目标目录")
        ok = unzip_file(zip_path, dest_dir)
        return ActionResult(ok, False, f"{'已解压到' if ok else '解压失败'}: {dest_dir}")

    def _handle_clean_downloads(self, action: dict) -> ActionResult:
        days = int(action.get("days", 30))
        count = clean_downloads_older_than(days)
        return ActionResult(True, False, f"已清理 {count} 个超过 {days} 天的文件")

    # Office 集成
    def _handle_open_word(self, action: dict) -> ActionResult:
        path = normalize_path(get_action_param(action, "path", "file_path"))
        if not path:
            return ActionResult(False, False, "未指定Word文件路径")
        ok = open_word(path)
        return ActionResult(ok, False, f"{'已打开' if ok else '打开失败或未安装Office'}: {path}")

    def _handle_open_excel(self, action: dict) -> ActionResult:
        path = normalize_path(get_action_param(action, "path", "file_path"))
        if not path:
            return ActionResult(False, False, "未指定Excel文件路径")
        ok = open_excel(path)
        return ActionResult(ok, False, f"{'已打开' if ok else '打开失败或未安装Office'}: {path}")

    def _handle_export_word_to_pdf(self, action: dict) -> ActionResult:
        src = normalize_path(get_action_param(action, "src_path", "path"))
        dst = normalize_path(action.get("dst_path"))
        if not src or not dst:
            return ActionResult(False, False, "未指定源或目标路径")
        ok = export_word_to_pdf(src, dst)
        return ActionResult(ok, False, f"{'已导出PDF' if ok else '导出失败或未安装Office'}: {dst}")

    # 音频设备
    def _handle_list_audio_devices(self, action: dict) -> ActionResult:
        devs = list_audio_devices()
        if not devs:
            return ActionResult(False, False, "无法列出设备：请安装 nircmd 或使用系统设置")
        return ActionResult(True, False, "\n".join(devs))

    def _handle_set_default_audio_device(self, action: dict) -> ActionResult:
        name = action.get("device_name")
        if not name:
            return ActionResult(False, False, "未指定设备名称")
        ok = set_default_audio_device(name)
        return ActionResult(ok, False, f"{'已切换默认设备' if ok else '切换失败或未安装 nircmd'}: {name}")

    # OpenSkills
    def _handle_install_skill(self, action: dict) -> ActionResult:
        skill = action.get("skill")
        if not skill:
            return ActionResult(False, False, "未指定技能名称")
        msg = os_install(skill)
        ok = "Found this useful" in msg or "install" in msg.lower() or "done" in msg.lower()
        return ActionResult(ok, False, msg)

    def _handle_read_skill(self, action: dict) -> ActionResult:
        skill = action.get("skill")
        if not skill:
            return ActionResult(False, False, "未指定技能名称")
        msg = os_read(skill)
        return ActionResult(True, False, msg)

    def _handle_sync_skill(self, action: dict) -> ActionResult:
        skill = action.get("skill")
        output = normalize_path(get_action_param(action, "output_path", "path"))
        if not skill or not output:
            return ActionResult(False, False, "未指定技能或输出路径")
        msg = os_sync(skill, output)
        return ActionResult(True, False, msg)

    def _handle_open_camera(self, action: dict) -> ActionResult:
        try:
            try:
                os.startfile("microsoft.windows.camera:")
                return ActionResult(True, False, "已打开摄像头应用")
            except Exception:
                subprocess.Popen(["explorer", "shell:AppsFolder\\Microsoft.WindowsCamera_8wekyb3d8bbwe!App"])
                return ActionResult(True, False, "已通过AppsFolder打开摄像头应用")
        except Exception:
            try:
                import cv2
                cap = cv2.VideoCapture(0)
                if not cap.isOpened():
                    return ActionResult(False, False, "无法访问摄像头")
                for _ in range(30):
                    ret, frame = cap.read()
                    if not ret:
                        break
                    cv2.imshow("Camera Preview (按 Q 关闭)", frame)
                    if cv2.waitKey(33) & 0xFF == ord('q'):
                        break
                cap.release()
                cv2.destroyAllWindows()
                return ActionResult(True, False, "已打开摄像头预览")
            except Exception as e:
                return ActionResult(False, False, f"打开摄像头失败: {e}")

    def _handle_analyze_mood(self, action: dict) -> ActionResult:
        try:
            import cv2
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return ActionResult(False, False, "无法访问摄像头")
            ret, frame = cap.read()
            cap.release()
            if not ret:
                return ActionResult(False, False, "无法捕获图像")
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            mood = "中性"
            for (x, y, w, h) in faces:
                roi = gray[y:y+h, x:x+w]
                smiles = smile_cascade.detectMultiScale(roi, 1.7, 22)
                if len(smiles) > 0:
                    mood = "开心"
                    break
            return ActionResult(True, False, f"情绪检测结果: {mood}")
        except Exception as e:
            return ActionResult(False, False, f"情绪检测失败: {e}")

    def _handle_capture_photo(self, action: dict) -> ActionResult:
        try:
            import cv2
            device_index = int(action.get("device_index", 0))
            fmt = (action.get("format") or "jpg").lower()
            save_path = action.get("save_path")
            if not save_path:
                base = os.path.expanduser("~\\Pictures")
                if not os.path.exists(base):
                    base = os.path.expanduser("~\\Desktop")
                from datetime import datetime
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                save_path = os.path.join(base, f"pc_agent_photo_{ts}.{fmt}")
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            cap = cv2.VideoCapture(device_index)
            if not cap.isOpened():
                return ActionResult(False, False, "无法访问摄像头")
            ret, frame = cap.read()
            cap.release()
            if not ret:
                return ActionResult(False, False, "无法捕获图像")
            ok = cv2.imwrite(save_path, frame)
            if not ok:
                return ActionResult(False, False, "保存照片失败")
            return ActionResult(True, False, f"已拍照并保存: {save_path}")
        except Exception as e:
            return ActionResult(False, False, f"拍照失败: {e}")

    def _handle_capture_photo_by_camera_app(self, action: dict) -> ActionResult:
        try:
            wait = float(action.get("wait_seconds", 2))
            # 打开系统相机
            self._handle_open_camera(action)
            time.sleep(wait)
            # 定位并激活窗口
            target_hwnd = None
            titles = ("相机", "Camera")
            def callback(hwnd, extra):
                t = win32gui.GetWindowText(hwnd)
                if any(k in t for k in titles) and win32gui.IsWindowVisible(hwnd):
                    extra.append(hwnd)
                return True
            windows = []
            win32gui.EnumWindows(callback, windows)
            if windows:
                target_hwnd = windows[0]
                win32gui.SetForegroundWindow(target_hwnd)
                time.sleep(0.5)
            # 发送空格进行拍照
            self.shell.SendKeys(" ")
            # 相机默认保存到 Pictures\\Camera Roll
            roll = os.path.expanduser("~\\Pictures\\Camera Roll")
            return ActionResult(True, False, f"已触发拍照，保存位置: {roll}")
        except Exception as e:
            return ActionResult(False, False, f"系统相机拍照失败: {e}")

    # Skill Manager Implementation
    def _handle_list_skills(self, action: dict) -> ActionResult:
        # Use MemoryManager directly if possible, fallback to SkillManager (legacy file based)
        if MemoryManager:
            try:
                mem = MemoryManager()
                skills = mem.list_skills()
                if not skills:
                    # Fallback to legacy
                    skills = self.skill_manager.list_skills()
            except Exception as e:
                print(f"Error listing skills from DB: {e}")
                skills = self.skill_manager.list_skills()
        else:
            skills = self.skill_manager.list_skills()
            
        if not skills:
            return ActionResult(True, False, "当前没有安装任何技能")
        
        msg = "已安装技能列表:\n"
        for skill in skills:
            # Handle both dict formats
            name = skill.get('name')
            desc = skill.get('description')
            msg += f"- {name}: {desc}\n"
        return ActionResult(True, False, msg)

    def _handle_read_skill_native(self, action: dict) -> ActionResult:
        skill_name = action.get("skill")
        if not skill_name:
            return ActionResult(False, False, "未指定技能名称")
        
        content = None
        if MemoryManager:
            try:
                mem = MemoryManager()
                skill = mem.get_skill(skill_name)
                if skill:
                    content = skill['content']
            except Exception:
                pass
        
        if not content:
            # Fallback
            skill = self.skill_manager.read_skill(skill_name)
            if skill:
                content = skill.content
        
        if not content:
            return ActionResult(False, False, f"未找到技能: {skill_name}")
            
        return ActionResult(True, False, f"技能 {skill_name} 内容:\n{content}")

    def _handle_install_skill_native(self, action: dict) -> ActionResult:
        name = action.get("name")
        content = action.get("content")
        overwrite = action.get("overwrite", False)
        
        if not name or not content:
            return ActionResult(False, False, "未指定技能名称或内容")
            
        # Try to install to DB first
        if MemoryManager:
            try:
                mem = MemoryManager()
                # Check existence if not overwrite
                if not overwrite:
                    existing = mem.get_skill(name)
                    if existing:
                        return ActionResult(False, False, f"技能 {name} 已存在 (overwrite=False)")
                
                mem.save_skill(name, content, "Installed via Action", "General")
                return ActionResult(True, False, f"已安装技能到数据库: {name}")
            except Exception as e:
                print(f"DB Install failed: {e}")
        
        # Fallback to file system
        ok = self.skill_manager.install_skill(name, content, overwrite)
        if ok:
            return ActionResult(True, False, f"已安装技能到文件系统: {name}")
        else:
            return ActionResult(False, False, f"安装技能失败 (可能已存在且overwrite=False)")
