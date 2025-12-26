import urllib.parse
from actions import ActionHandler


def open_douyin_fun():
    handler = ActionHandler()
    q = urllib.parse.quote_plus("好玩的视频")
    url = f"https://www.douyin.com/search/{q}"
    handler.execute({"_metadata": "do", "action": "OpenURL", "url": url})


if __name__ == "__main__":
    open_douyin_fun()

