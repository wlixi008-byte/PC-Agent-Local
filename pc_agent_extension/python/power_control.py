import os
import argparse
import sys
import time

def shutdown(timeout=60, force=False):
    """
    Shuts down the computer after a specified timeout (in seconds).
    """
    print(f"系统将在 {timeout} 秒后关机。请保存所有未保存的工作！")
    print(f"System will shutdown in {timeout} seconds. Please save your work!")
    
    if sys.platform == 'win32':
        # /s = shutdown, /t = time in seconds, /f = force close apps
        cmd = f"shutdown /s /t {timeout}"
        if force:
            cmd += " /f"
        os.system(cmd)
    else:
        # Unix-like (Linux/macOS)
        minutes = max(1, timeout // 60)
        os.system(f"shutdown -h +{minutes}")

def restart(timeout=60, force=False):
    """
    Restarts the computer after a specified timeout.
    """
    print(f"系统将在 {timeout} 秒后重启...")
    
    if sys.platform == 'win32':
        cmd = f"shutdown /r /t {timeout}"
        if force:
            cmd += " /f"
        os.system(cmd)
    else:
        minutes = max(1, timeout // 60)
        os.system(f"shutdown -r +{minutes}")

def cancel():
    """
    Cancels any pending shutdown or restart.
    """
    print("正在取消计划的关机/重启操作...")
    print("Cancelling scheduled shutdown/restart...")
    
    if sys.platform == 'win32':
        # Check if shutdown is in progress not easily possible via standard cmd, 
        # but running /a is safe even if nothing is pending (it will just error/warn)
        exit_code = os.system("shutdown /a")
        if exit_code == 0:
            print("成功取消。")
        else:
            print("没有正在进行的关机计划，或者取消失败。")
    else:
        os.system("shutdown -c")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PC Agent Power Control Skill")
    parser.add_argument("action", choices=["shutdown", "restart", "cancel"], help="Action to perform")
    parser.add_argument("--timeout", type=int, default=60, help="Timeout in seconds (default: 60)")
    parser.add_argument("--force", action="store_true", help="Force close running applications without warning")
    
    args = parser.parse_args()
    
    if args.action == "shutdown":
        shutdown(args.timeout, args.force)
    elif args.action == "restart":
        restart(args.timeout, args.force)
    elif args.action == "cancel":
        cancel()
