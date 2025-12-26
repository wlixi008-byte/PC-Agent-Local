import pyautogui
import time
import subprocess
import pyperclip
import os

def type_url(origin, destination):
    # Construct URL
    # Note: When pasting into Chrome address bar, we don't necessarily need to URL encode
    # Chrome handles it. But to be safe, we can.
    # Actually, pasting raw Chinese characters into Chrome address bar works perfectly.
    
    url = f"https://map.baidu.com/dir/{origin}/{destination}?mode=driving"
    
    print(f"Target URL: {url}")
    
    # 1. Open Chrome
    print("Launching Chrome...")
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    
    if os.path.exists(chrome_path):
        subprocess.Popen(chrome_path)
    else:
        # Fallback to system start
        os.system("start chrome")
    
    # 2. Wait for Chrome to be ready
    # Give it enough time to launch and focus
    print("Waiting for browser (4s)...")
    time.sleep(4) 
    
    # 3. Focus Address Bar (Ctrl+L)
    print("Focusing address bar...")
    # Sometimes window focus is lost, let's try to click middle of screen? No, risky.
    # Just try hotkey.
    pyautogui.hotkey('ctrl', 'l')
    time.sleep(1)
    
    # 4. Copy URL to clipboard
    pyperclip.copy(url)
    
    # 5. Paste (Ctrl+V)
    print("Pasting URL...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)
    
    # 6. Enter
    print("Pressing Enter...")
    pyautogui.press('enter')
    
    print("Navigation triggered.")

if __name__ == "__main__":
    type_url("都市之门", "春天花园小区")
