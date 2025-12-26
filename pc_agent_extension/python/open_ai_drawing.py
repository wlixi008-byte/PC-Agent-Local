"""
打开AI绘画网站进行文生图
"""

from actions import ActionHandler

def open_ai_drawing():
    """打开AI绘画网站进行文生图"""
    handler = ActionHandler()

    print("=" * 60)
    print("打开AI绘画网站")
    print("=" * 60)

    ai_drawing_url = "https://ok-ai-v5-0-908396074998.us-west1.run.app/"

    print(f"\n正在打开AI绘画网站: {ai_drawing_url}")

    result = handler.execute({
        "_metadata": "do",
        "action": "OpenURL",
        "url": ai_drawing_url
    })

    if result.success:
        print("✓ 成功打开AI绘画网站")
        print(f"消息: {result.message}")
    else:
        print("✗ 打开AI绘画网站失败")
        print(f"错误: {result.message}")
        return

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. AI绘画网站已打开")
    print("2. 在对话框中输入您想要生成的图片描述")
    print("3. 例如:")
    print("   - '一只可爱的小猫'")
    print("   - '美丽的日落风景'")
    print("   - '未来城市的科幻场景'")
    print("   - '中国传统山水画'")
    print("\n4. 输入描述后，点击生成按钮即可生成图片")
    print("5. 您可以多次尝试不同的描述来生成不同的图片")

if __name__ == "__main__":
    open_ai_drawing()
