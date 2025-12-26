import os
import shutil
import zipfile
import time
from typing import List


def zip_files(files: List[str], zip_path: str) -> bool:
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                if os.path.exists(f):
                    zf.write(f, arcname=os.path.basename(f))
        return os.path.exists(zip_path)
    except Exception:
        return False


def unzip_file(zip_path: str, dest_dir: str) -> bool:
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(dest_dir)
        return True
    except Exception:
        return False


def clean_downloads_older_than(days: int) -> int:
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.exists(downloads):
        return 0
    threshold = time.time() - days * 86400
    count = 0
    for root, dirs, files in os.walk(downloads):
        for name in files:
            path = os.path.join(root, name)
            try:
                if os.path.getmtime(path) < threshold:
                    os.remove(path)
                    count += 1
            except Exception:
                pass
    return count

