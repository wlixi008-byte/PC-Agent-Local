import os
from typing import Optional, Tuple

try:
    import mss
except Exception:
    mss = None

try:
    from PIL import ImageGrab
except Exception:
    ImageGrab = None

from .clipboard_ops import save_image as cb_save_image
from .utils import normalize_path


def capture_screenshot(path: str) -> bool:
    path = normalize_path(path)
    if mss is not None:
        with mss.mss() as sct:
            sct.shot(output=path)
            return os.path.exists(path)
    if ImageGrab is not None:
        img = ImageGrab.grab()
        img.save(path)
        return os.path.exists(path)
    # 回退：PrintScreen -> 剪贴板保存
    import win32com.client
    shell = win32com.client.Dispatch("WScript.Shell")
    shell.SendKeys("{PRTSC}")
    return cb_save_image(path)


def capture_active_window(path: str) -> bool:
    path = normalize_path(path)
    if ImageGrab is not None:
        import win32gui
        hwnd = win32gui.GetForegroundWindow()
        rect = win32gui.GetWindowRect(hwnd)
        img = ImageGrab.grab(bbox=rect)
        img.save(path)
        return os.path.exists(path)
    # 无法精确获取窗口时，回退整屏
    return capture_screenshot(path)


def capture_region(path: str, region: Tuple[int, int, int, int]) -> bool:
    path = normalize_path(path)
    if ImageGrab is not None:
        img = ImageGrab.grab(bbox=region)
        img.save(path)
        return os.path.exists(path)
    # 回退整屏
    return capture_screenshot(path)

