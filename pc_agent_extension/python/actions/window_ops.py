import win32gui
import win32con
import win32api
from typing import List, Tuple, Optional


def list_windows() -> List[Tuple[int, str]]:
    result: List[Tuple[int, str]] = []
    def callback(hwnd, extra):
        title = win32gui.GetWindowText(hwnd)
        if title and win32gui.IsWindowVisible(hwnd):
            extra.append((hwnd, title))
        return True
    win32gui.EnumWindows(callback, result)
    return result


def find_window_by_title(partial_title: str) -> Optional[int]:
    windows = list_windows()
    for hwnd, title in windows:
        if partial_title.lower() in title.lower():
            return hwnd
    return None


def activate_window(partial_title: str) -> bool:
    hwnd = find_window_by_title(partial_title)
    if hwnd:
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        win32gui.SetForegroundWindow(hwnd)
        return True
    return False


def minimize_window(partial_title: str) -> bool:
    hwnd = find_window_by_title(partial_title)
    if hwnd:
        win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
        return True
    return False


def close_window_by_title(partial_title: str) -> bool:
    hwnd = find_window_by_title(partial_title)
    if hwnd:
        win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
        return True
    return False


def move_resize_window(partial_title: str, x: int, y: int, w: int, h: int) -> bool:
    hwnd = find_window_by_title(partial_title)
    if hwnd:
        win32gui.MoveWindow(hwnd, x, y, w, h, True)
        return True
    return False

