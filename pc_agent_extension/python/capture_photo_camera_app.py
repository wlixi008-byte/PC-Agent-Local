from actions import ActionHandler
import os
import time
import subprocess


def capture_via_camera_app():
    handler = ActionHandler()
    r = handler.execute({
        "_metadata": "do",
        "action": "CapturePhotoByCameraApp",
        "wait_seconds": 2
    })
    print(r.message)
    time.sleep(2)
    roll = os.path.expanduser("~\\Pictures\\Camera Roll")
    if os.path.exists(roll):
        subprocess.Popen(["explorer", roll])


if __name__ == "__main__":
    capture_via_camera_app()

