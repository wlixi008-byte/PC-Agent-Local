import ctypes
import time

def bring_sketchup_to_front():
    user32 = ctypes.windll.user32
    
    # Callback for EnumWindows
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    
    def enum_windows_proc(hwnd, lParam):
        length = user32.GetWindowTextLengthW(hwnd)
        if length > 0:
            buff = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buff, length + 1)
            title = buff.value
            
            # Look for "SketchUp" or "欢迎使用 SketchUp"
            if "SketchUp" in title:
                print(f"Found SketchUp window: {title} (HWND: {hwnd})")
                
                # Check if visible
                if user32.IsWindowVisible(hwnd):
                    # SW_RESTORE = 9
                    user32.ShowWindow(hwnd, 9)
                    # SetForegroundWindow
                    user32.SetForegroundWindow(hwnd)
                    return False # Stop enumerating after finding one
        return True

    print("Searching for SketchUp window...")
    user32.EnumWindows(WNDENUMPROC(enum_windows_proc), 0)

if __name__ == "__main__":
    try:
        bring_sketchup_to_front()
    except Exception as e:
        print(f"Error: {e}")
