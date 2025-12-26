from actions import ActionHandler


def analyze():
    handler = ActionHandler()
    r1 = handler.execute({"_metadata": "do", "action": "OpenCamera"})
    r2 = handler.execute({"_metadata": "do", "action": "AnalyzeMood"})
    print(r1.message)
    print(r2.message)


if __name__ == "__main__":
    analyze()

