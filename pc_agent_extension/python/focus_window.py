import ctypes
import time
import sys

def bring_window_to_front(window_title_keyword):
    user32 = ctypes.windll.user32
    
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    
    found_hwnd = None
    
    def enum_windows_proc(hwnd, lParam):
        nonlocal found_hwnd
        length = user32.GetWindowTextLengthW(hwnd)
        if length > 0:
            buff = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buff, length + 1)
            title = buff.value
            
            if window_title_keyword.lower() in title.lower():
                # Prefer visible windows
                if user32.IsWindowVisible(hwnd):
                    print(f"Found Window: {title} (HWND: {hwnd})")
                    found_hwnd = hwnd
                    return False
        return True

    print(f"Searching for window with keyword: '{window_title_keyword}'...")
    user32.EnumWindows(WNDENUMPROC(enum_windows_proc), 0)
    
    if found_hwnd:
        # Restore if minimized (SW_RESTORE = 9)
        user32.ShowWindow(found_hwnd, 9)
        # Bring to front
        user32.SetForegroundWindow(found_hwnd)
        print("Window brought to front.")
    else:
        print("Window not found.")

if __name__ == "__main__":
    keyword = sys.argv[1] if len(sys.argv) > 1 else "Edge"
    # Wait a bit for the app to start
    time.sleep(2)
    bring_window_to_front(keyword)
