from actions import ActionHandler


def dim_screen():
    handler = ActionHandler()
    handler.execute({
        "_metadata": "do",
        "action": "SetBrightness",
        "brightness": 40
    })


if __name__ == "__main__":
    dim_screen()

