import platform
import psutil
from typing import List, Dict


def get_system_info() -> Dict:
    info = {
        "platform": platform.platform(),
        "python_version": platform.python_version(),
        "cpu_percent": psutil.cpu_percent(interval=0.3),
        "memory": {
            "total": psutil.virtual_memory().total,
            "available": psutil.virtual_memory().available,
            "percent": psutil.virtual_memory().percent,
        },
        "disk": [],
    }
    for part in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(part.mountpoint)
            info["disk"].append({
                "device": part.device,
                "mountpoint": part.mountpoint,
                "total": usage.total,
                "used": usage.used,
                "free": usage.free,
                "percent": usage.percent,
            })
        except Exception:
            pass
    return info


def get_processes() -> List[Dict]:
    procs = []
    for p in psutil.process_iter(["pid", "name", "username"]):
        procs.append(p.info)
    return procs


def kill_process_by_name(name: str) -> bool:
    ok = False
    for p in psutil.process_iter(["name", "pid"]):
        if p.info["name"] and name.lower() in p.info["name"].lower():
            try:
                p.terminate()
                ok = True
            except Exception:
                pass
    return ok

