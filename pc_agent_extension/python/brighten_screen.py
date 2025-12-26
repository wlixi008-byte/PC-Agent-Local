from actions import ActionHandler


def brighten_screen():
    handler = ActionHandler()
    handler.execute({
        "_metadata": "do",
        "action": "SetBrightness",
        "brightness": 100
    })


if __name__ == "__main__":
    brighten_screen()

