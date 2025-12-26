"""
Universal Product Search Script
This script implements a standardized workflow for product research:
1. Search for recommendations and cost-performance analysis.
2. Search for current market prices of popular models.
3. Search for video reviews (Bilibili/YouTube).

Usage:
    python universal_search.py "product_name" "budget" [browser]
    
Example:
    python universal_search.py "mechanical keyboard" "under 200"
"""

import sys
import os
import time
import argparse
import ctypes
from ctypes import wintypes

# Add pc_agent to path to use ActionHandler
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from actions.handler import ActionHandler

def focus_browser(browser_name="edge"):
    """
    Bring the browser window to the front using Windows API.
    """
    print(f"Attempting to bring {browser_name} to front...")
    
    user32 = ctypes.windll.user32
    
    # Define callback for EnumWindows
    WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    
    found_hwnd = None
    
    def enum_windows_callback(hwnd, lParam):
        nonlocal found_hwnd
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            if length > 0:
                buff = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buff, length + 1)
                title = buff.value.lower()
                
                # Check for browser name in title
                # Edge usually has "Edge" or "Profile" in title, Chrome has "Chrome"
                if browser_name in title:
                    # Avoid bringing the python console itself to front if it matches somehow
                    found_hwnd = hwnd
                    return False # Stop enumeration
        return True

    user32.EnumWindows(WNDENUMPROC(enum_windows_callback), 0)
    
    if found_hwnd:
        # SW_RESTORE = 9
        user32.ShowWindow(found_hwnd, 9)
        user32.SetForegroundWindow(found_hwnd)
        print(f"Browser window focused.")
    else:
        print(f"Could not find a window with '{browser_name}' in title.")

def search_product(product_name, budget, browser="edge"):
    handler = ActionHandler()
    
    print(f"Starting universal search for: {product_name} ({budget})...")
    
    current_year = time.strftime("%Y")
    
    # 1. Recommendations & Cost-Performance
    query_rec = f"{current_year} {budget} {product_name} 推荐 性价比"
    print(f"1. Searching Recommendations: {query_rec}")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": query_rec,
        "browser": browser
    })
    time.sleep(1)
    
    # 2. Price Check (Top Models/General)
    # We add "price" or "buying guide" to get shopping results
    query_price = f"{product_name} 热门型号 价格"
    print(f"2. Searching Prices: {query_price}")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": query_price,
        "browser": browser
    })
    time.sleep(1)
    
    # 3. Video Reviews (Bilibili is best for CN reviews)
    query_review = f"site:bilibili.com {product_name} 测评 避坑"
    print(f"3. Searching Reviews: {query_review}")
    handler.execute({
        "_metadata": "do",
        "action": "SearchBrowser",
        "query": query_review,
        "browser": browser
    })
    
    print("\nSearch complete! Focusing browser...")
    time.sleep(1) # Wait for windows to open
    focus_browser(browser)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Universal Product Search")
    parser.add_argument("product", help="Name of the product")
    parser.add_argument("budget", help="Budget constraint (e.g., '100元以下')")
    parser.add_argument("--browser", default="edge", help="Browser to use")
    
    args = parser.parse_args()
    
    search_product(args.product, args.budget, args.browser)
