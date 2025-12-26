from actions import ActionHandler
import os


def capture_photo():
    handler = ActionHandler()
    pictures = os.path.expanduser("~\\Pictures")
    if not os.path.exists(pictures):
        pictures = os.path.expanduser("~\\Desktop")
    result = handler.execute({
        "_metadata": "do",
        "action": "CapturePhoto",
        "save_path": os.path.join(pictures, "pc_agent_photo.jpg"),
        "format": "jpg",
        "device_index": 0
    })
    print(result.message)


if __name__ == "__main__":
    capture_photo()

