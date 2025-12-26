import subprocess
import sys
import os

# Path to Chrome executable
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def open_url(url):
    """
    Opens the given URL in Google Chrome using subprocess.
    """
    print(f"Opening {url}...")
    
    try:
        if os.path.exists(CHROME_PATH):
            print("Action: Opening in Chrome via subprocess...")
            # Using Popen to detach the process so it doesn't block or close when script ends
            subprocess.Popen([CHROME_PATH, url])
        else:
            print("Chrome not found at default location. Trying default browser...")
            try:
                os.startfile(url)
            except Exception:
                import webbrowser
                webbrowser.open(url)
    except Exception as e:
        print(f"Error opening browser: {e}")
        try:
            import webbrowser
            webbrowser.open(url)
        except:
            pass

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
        open_url(url)
    else:
        print("Usage: python browser_utils.py <url>")
