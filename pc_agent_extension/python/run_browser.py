from actions.handler import ActionHandler

def main():
    print("正在尝试打开浏览器...")
    handler = ActionHandler()
    result = handler.execute({
        "_metadata": "do",
        "action": "OpenBrowser",
        "browser": "default"
    })
    
    if result.success:
        print(f"成功: {result.message}")
    else:
        print(f"失败: {result.message}")

if __name__ == "__main__":
    main()
