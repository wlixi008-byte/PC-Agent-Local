from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import urllib.parse
import time
import sys

def navigate_route_selenium(origin, destination):
    print(f"Preparing navigation: {origin} -> {destination}")
    
    try:
        options = Options()
        # "detach": True keeps the browser open after script ends
        options.add_experimental_option("detach", True)
        options.add_argument("--start-maximized")
        # Disable automation banner to make it look cleaner
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)

        print("Setting up Chrome Driver (this may take a moment)...")
        # specific version not needed usually, manager finds the right one
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # Construct URL with encoding
        base_url = "https://map.baidu.com/dir"
        url = f"{base_url}/{urllib.parse.quote(origin)}/{urllib.parse.quote(destination)}?mode=driving"
        
        print(f"Opening URL: {url}")
        driver.get(url)
        
        print("Browser launched successfully.")
        
    except Exception as e:
        print(f"Selenium Error: {e}")
        print("Falling back to system default method...")
        import webbrowser
        webbrowser.open(f"https://map.baidu.com/dir/{origin}/{destination}")

if __name__ == "__main__":
    navigate_route_selenium("都市之门", "春天花园小区")
