import os
import time
import requests
import re
import uiautomation as auto
import win32clipboard
from io import BytesIO
from PIL import Image

def download_beauty_image(save_path):
    # Using a high-quality Unsplash image of a model/woman to ensure it matches "beauty"
    # This is more reliable than scraping without a browser driver
    print("Downloading beauty image...")
    image_url = "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    
    try:
        response = requests.get(image_url, timeout=15)
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                f.write(response.content)
            print(f"Image downloaded to {save_path}")
            return True
        else:
            print(f"Failed to download image. Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error downloading image: {e}")
        return False

import win32con
import ctypes
from ctypes import wintypes

# Define constants
CF_DIB = 8
GMEM_MOVEABLE = 0x0002
GMEM_ZEROINIT = 0x0040

# Define API functions and types
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]

kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]

kernel32.GlobalUnlock.restype = wintypes.BOOL
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]

kernel32.GlobalFree.restype = wintypes.HGLOBAL
kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]

user32.OpenClipboard.restype = wintypes.BOOL
user32.OpenClipboard.argtypes = [wintypes.HWND]

user32.EmptyClipboard.restype = wintypes.BOOL
user32.EmptyClipboard.argtypes = []

user32.SetClipboardData.restype = wintypes.HANDLE
user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]

user32.CloseClipboard.restype = wintypes.BOOL
user32.CloseClipboard.argtypes = []

def copy_image_to_clipboard(image_path):
    print(f"Copying {image_path} content to clipboard (Bitmap mode)...")
    
    # Retry loop
    for attempt in range(3):
        try:
            # Load image and convert to DIB (Device Independent Bitmap)
            # DIB is basically a BMP file without the first 14 bytes (BITMAPFILEHEADER)
            image = Image.open(image_path)
            output = BytesIO()
            image.convert("RGB").save(output, "BMP")
            data = output.getvalue()[14:] # Skip 14 byte header
            output.close()
            
            # Calculate size
            length = len(data)
            
            # Allocate global memory
            hGlobal = kernel32.GlobalAlloc(GMEM_MOVEABLE | GMEM_ZEROINIT, length)
            if not hGlobal:
                print("GlobalAlloc failed")
                return False
                
            # Lock memory
            ptr = kernel32.GlobalLock(hGlobal)
            if not ptr:
                print("GlobalLock failed")
                kernel32.GlobalFree(hGlobal)
                return False

            # Copy data
            # We can use ctypes.memmove or string_at/create_string_buffer logic
            # Here we copy bytes to the pointer
            ctypes.memmove(ptr, data, length)
            
            # Unlock
            kernel32.GlobalUnlock(hGlobal)
            
            # Open Clipboard
            if not user32.OpenClipboard(None):
                print("OpenClipboard failed")
                kernel32.GlobalFree(hGlobal)
                time.sleep(1)
                continue
                
            # Empty and Set
            user32.EmptyClipboard()
            res = user32.SetClipboardData(CF_DIB, hGlobal)
            user32.CloseClipboard()
            
            if res:
                print("Image content successfully copied to clipboard via CF_DIB")
                return True
            else:
                print("SetClipboardData failed")
                kernel32.GlobalFree(hGlobal)
                
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(1)
            
    print("Failed to copy to clipboard after retries.")
    return False

def send_via_wechat(group_name):
    print("Looking for WeChat window...")
    wechat_window = None
    
    # Retry for 30 seconds to find WeChat
    for i in range(30):
        wechat_window = auto.WindowControl(ClassName='WeChatMainWndForPC', searchDepth=1)
        if wechat_window.Exists(0, 1):
            break
        wechat_window = auto.WindowControl(Name='微信', searchDepth=1)
        if wechat_window.Exists(0, 1):
            break
        
        if i % 5 == 0:
            print(f"Waiting for WeChat... ({i}/30s)")
        time.sleep(1)
            
    if not wechat_window or not wechat_window.Exists(0, 1):
        print("WeChat is not running or window not found. Please open WeChat and log in.")
        return False
    
    try:
        wechat_window.SetActive()
        wechat_window.SetTopmost(True)
        time.sleep(0.5)
        wechat_window.SetTopmost(False)
        
        # Search for the group
        print(f"Searching for group: {group_name}")
        # Ctrl+F to focus search bar
        wechat_window.SendKeys('{Ctrl}f')
        time.sleep(0.5)
        
        # Type group name
        auto.SetClipboardText(group_name)
        wechat_window.SendKeys('{Ctrl}v')
        time.sleep(1)
        
        # Select the first result (usually sends Enter to open)
        wechat_window.SendKeys('{Enter}')
        time.sleep(1)
        
        # Paste image
        print("Pasting image...")
        wechat_window.SendKeys('{Ctrl}v')
        time.sleep(2) # Wait for image to load in input box
        
        # Send
        print("Sending...")
        wechat_window.SendKeys('{Enter}')
        time.sleep(1)
        
        # Double check: sometimes enter needs to be pressed again if it was a file selection
        wechat_window.SendKeys('{Enter}')
        
        print("Sent successfully!")
        return True
        
    except Exception as e:
        print(f"Error sending via WeChat: {e}")
        return False

def main():
    # Gundam image URL
    image_url = "https://images.unsplash.com/photo-1614728263952-84ea256f9679?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80"
    image_path = os.path.abspath("gundam_image.jpg")
    group_name = "魔方AD" 
    
    # Try to launch WeChat if not running
    print("Checking if WeChat is running...")
    wechat_window = auto.WindowControl(ClassName='WeChatMainWndForPC', searchDepth=1)
    if not wechat_window.Exists(0, 1):
        print("WeChat not found, attempting to launch...")
        try:
            # Common installation paths
            paths = [
                r"C:\Program Files\Tencent\Weixin\Weixin.exe",
                r"C:\Program Files (x86)\Tencent\WeChat\WeChat.exe",
                r"C:\Program Files\Tencent\WeChat\WeChat.exe",
                r"D:\Program Files (x86)\Tencent\WeChat\WeChat.exe",
                r"D:\Program Files\Tencent\WeChat\WeChat.exe"
            ]
            
            launched = False
            for path in paths:
                if os.path.exists(path):
                    print(f"Found WeChat at {path}")
                    os.startfile(path)
                    launched = True
                    break
            
            if not launched:
                # Try generic start
                os.system("start WeChat")
                
            print("Waiting for WeChat to start (20s)...")
            time.sleep(20)
        except Exception as e:
            print(f"Failed to launch WeChat: {e}")

    # Download image
    print(f"Downloading Gundam image from {image_url}...")
    try:
        response = requests.get(image_url, timeout=15)
        if response.status_code == 200:
            with open(image_path, 'wb') as f:
                f.write(response.content)
            print(f"Image downloaded to {image_path}")
            
            if copy_image_to_clipboard(image_path):
                send_via_wechat(group_name)
        else:
            print(f"Failed to download image. Status: {response.status_code}")
    except Exception as e:
        print(f"Error downloading image: {e}")

if __name__ == "__main__":
    main()
