import os
from typing import Any, Optional
import subprocess
import ctypes


def get_action_param(action: dict[str, Any], *keys: str, default: Any = None) -> Any:
    for k in keys:
        if k in action and action[k] is not None:
            return action[k]
    return default


def normalize_path(path: Optional[str]) -> Optional[str]:
    if not path:
        return path
    p = os.path.expandvars(path)
    p = os.path.expanduser(p)
    # Preserve non-existent absolute-like inputs while normalizing separators
    p = p.replace("/", "\\")
    try:
        if os.path.exists(p):
            p = os.path.abspath(p)
    except Exception:
        pass
    return p


def set_brightness_wmi(percent: int) -> bool:
    cmd = f"(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{int(percent)})"
    try:
        subprocess.run(["powershell", "-NoProfile", "-Command", cmd], check=True, capture_output=True)
        return True
    except Exception:
        return False


def apply_gamma_brightness(percent: int) -> bool:
    factor = max(0.1, min(1.0, percent / 100.0))
    ramp = (ctypes.c_ushort * (256 * 3))()
    for i in range(256):
        val = int(min(65535, max(0, int(i * 256 * factor))))
        ramp[i] = val
        ramp[256 + i] = val
        ramp[512 + i] = val
    hdc = ctypes.windll.user32.GetDC(0)
    try:
        res = ctypes.windll.gdi32.SetDeviceGammaRamp(hdc, ctypes.byref(ramp))
        return bool(res)
    finally:
        ctypes.windll.user32.ReleaseDC(0, hdc)

