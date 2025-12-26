import pyautogui
import time
import pyperclip
import os
import ctypes

def bring_chrome_to_front():
    user32 = ctypes.windll.user32
    hwnd = 0
    
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    
    def enum_handler(h, ctx):
        nonlocal hwnd
        length = user32.GetWindowTextLengthW(h)
        buff = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(h, buff, length + 1)
        title = buff.value
        
        # Match Chrome window titles
        if "Chrome" in title or "Google Chrome" in title:
            if user32.IsWindowVisible(h):
                hwnd = h
                return False
        return True

    user32.EnumWindows(WNDENUMPROC(enum_handler), 0)
    
    if hwnd:
        # 9 = SW_RESTORE
        user32.ShowWindow(hwnd, 9)
        user32.SetForegroundWindow(hwnd)
        return True
    return False

def search_route(origin, destination):
    url = f"https://map.baidu.com/dir/{origin}/{destination}?mode=driving"
    print(f"Target: {url}")
    
    # 1. Ensure Chrome is running
    print("Launching/Checking Chrome...")
    os.system("start chrome")
    
    # 2. Wait and Focus
    print("Waiting for window focus...")
    found = False
    for i in range(5):
        if bring_chrome_to_front():
            found = True
            break
        time.sleep(1)
        
    if not found:
        print("Chrome window not found, assuming 'start chrome' opened it in foreground.")
    
    time.sleep(2) # Wait for page load/focus
    
    # 3. Focus Address Bar (Alt+D is standard Windows shortcut)
    print("Focusing address bar (Alt+D)...")
    pyautogui.hotkey('alt', 'd')
    time.sleep(0.5)
    
    # 4. Paste
    print("Pasting URL...")
    pyperclip.copy(url)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)
    
    # 5. Enter
    print("Pressing Enter...")
    pyautogui.press('enter')
    
    print("Navigation triggered.")

if __name__ == "__main__":
    search_route("都市之门", "春天花园小区")
