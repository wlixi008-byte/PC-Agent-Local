import shutil
import subprocess
from typing import List


def has_nircmd() -> bool:
    return shutil.which("nircmd") is not None


def list_audio_devices() -> List[str]:
    # 需要第三方工具，返回空列表并提示可安装 nircmd
    if not has_nircmd():
        return []
    out = subprocess.run(["nircmd", "showsounddevices"], capture_output=True, text=True)
    return out.stdout.splitlines()


def set_default_audio_device(device_name: str) -> bool:
    if not has_nircmd():
        return False
    try:
        subprocess.run(["nircmd", "setdefaultsounddevice", device_name], check=True)
        return True
    except Exception:
        return False

