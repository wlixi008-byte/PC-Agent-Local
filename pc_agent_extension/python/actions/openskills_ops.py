import shutil
import subprocess
import os


def has_openskills() -> bool:
    return shutil.which("openskills") is not None


def install(skill: str) -> str:
    if not has_openskills():
        return "未检测到 openskills CLI。请安装：npm i -g openskills"
    try:
        out = subprocess.run(["openskills", "install", skill], capture_output=True, text=True)
        return out.stdout or out.stderr
    except Exception as e:
        return f"安装失败: {e}"


def read(skill: str) -> str:
    if not has_openskills():
        return "未检测到 openskills CLI。请安装：npm i -g openskills"
    try:
        out = subprocess.run(["openskills", "read", skill], capture_output=True, text=True)
        return out.stdout or out.stderr
    except Exception as e:
        return f"读取失败: {e}"


def sync(skill: str, output_path: str) -> str:
    if not has_openskills():
        return "未检测到 openskills CLI。请安装：npm i -g openskills"
    try:
        out = subprocess.run(["openskills", "sync", skill, "--output", output_path, "--yes"], capture_output=True, text=True)
        return out.stdout or out.stderr
    except Exception as e:
        return f"同步失败: {e}"

