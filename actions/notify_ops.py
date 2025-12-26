import threading
import time

try:
    from win10toast import ToastNotifier
except Exception:
    ToastNotifier = None

import win32com.client


def show_toast(title: str, msg: str, duration: int = 3) -> bool:
    if ToastNotifier is not None:
        try:
            notifier = ToastNotifier()
            notifier.show_toast(title, msg, duration=duration, threaded=True)
            return True
        except Exception:
            pass
    # 回退到 WScript 弹窗
    try:
        shell = win32com.client.Dispatch("WScript.Shell")
        shell.Popup(f"{title}\n\n{msg}", duration, "通知", 0)
        return True
    except Exception:
        return False


def schedule_reminder(title: str, msg: str, delay_seconds: int = 10) -> None:
    def worker():
        time.sleep(delay_seconds)
        show_toast(title, msg)
    t = threading.Thread(target=worker, daemon=True)
    t.start()

