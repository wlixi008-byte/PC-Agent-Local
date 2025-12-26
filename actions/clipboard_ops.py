import win32clipboard as wcb
import win32con
from typing import Optional
import io

try:
    from PIL import Image
except Exception:
    Image = None


def get_text() -> str:
    wcb.OpenClipboard()
    try:
        data = wcb.GetClipboardData(win32con.CF_UNICODETEXT)
        return data
    finally:
        wcb.CloseClipboard()


def set_text(text: str) -> None:
    wcb.OpenClipboard()
    try:
        wcb.EmptyClipboard()
        wcb.SetClipboardData(win32con.CF_UNICODETEXT, text)
    finally:
        wcb.CloseClipboard()


def get_image() -> Optional[bytes]:
    if Image is None:
        return None
    wcb.OpenClipboard()
    try:
        if wcb.IsClipboardFormatAvailable(win32con.CF_DIB):
            dib = wcb.GetClipboardData(win32con.CF_DIB)
            return dib
        return None
    finally:
        wcb.CloseClipboard()


def save_image(path: str) -> bool:
    if Image is None:
        return False
    wcb.OpenClipboard()
    try:
        if wcb.IsClipboardFormatAvailable(win32con.CF_DIB):
            dib = wcb.GetClipboardData(win32con.CF_DIB)
            bio = io.BytesIO(dib)
            img = Image.open(bio)
            img.save(path)
            return True
        return False
    finally:
        wcb.CloseClipboard()

