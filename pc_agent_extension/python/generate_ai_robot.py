"""
在AI绘画网站中生成"AI机器人"图片
"""

from actions import ActionHandler
import time
import subprocess

def generate_ai_robot():
    """在AI绘画网站中生成AI机器人图片"""
    handler = ActionHandler()

    print("=" * 60)
    print("AI绘画 - 生成AI机器人图片")
    print("=" * 60)

    ai_drawing_url = "https://ok-ai-v5-0-908396074998.us-west1.run.app/"
    prompt_text = "AI机器人"

    # 步骤1: 打开AI绘画网站
    print(f"\n步骤1: 打开AI绘画网站: {ai_drawing_url}")

    result = handler.execute({
        "_metadata": "do",
        "action": "OpenURL",
        "url": ai_drawing_url
    })

    if not result.success:
        print("✗ 打开AI绘画网站失败")
        print(f"错误: {result.message}")
        return

    print("✓ 成功打开AI绘画网站")

    # 步骤2: 等待网站加载
    print("\n步骤2: 等待网站加载...")
    time.sleep(3)  # 等待3秒让网站加载
    print("✓ 网站加载完成")

    # 步骤3: 聚焦到"草图生成图像"栏的提示词输入框
    print("\n步骤3: 聚焦到'草图生成图像'栏的提示词输入框...")
    time.sleep(1)  # 等待1秒

    # 尝试使用多个Tab键聚焦到"草图生成图像"栏的输入框
    # 网页可能有多个输入区域，需要更多Tab键来定位到正确的输入框
    for i in range(10):
        handler.execute({
            "_metadata": "do",
            "action": "TypeText",
            "text": "{TAB}"
        })
        time.sleep(0.2)  # 每次Tab之间短暂等待

    time.sleep(0.5)  # 等待聚焦完成

    # 步骤4: 将文本复制到剪贴板
    print(f"\n步骤4: 复制提示词到剪贴板: {prompt_text}")
    try:
        # 使用Windows命令将文本复制到剪贴板
        subprocess.run(f'echo {prompt_text} | clip', shell=True, check=True)
        print("✓ 已复制到剪贴板")
    except Exception as e:
        print(f"✗ 复制到剪贴板失败: {e}")
        print("\n提示: 请手动在对话框中输入 'AI机器人' 并点击生成按钮")
        return

    # 步骤5: 粘贴文本
    print("\n步骤5: 粘贴文本到输入框...")
    handler.execute({
        "_metadata": "do",
        "action": "TypeText",
        "text": "^v"  # Ctrl+V
    })

    time.sleep(0.5)  # 等待粘贴完成
    print("✓ 已粘贴提示词")

    # 步骤6: 提示用户点击生成按钮
    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. ✓ 已打开AI绘画网站")
    print("2. ✓ 已聚焦到输入框")
    print("3. ✓ 已输入提示词: 'AI机器人'")
    print("4. 请点击 '生成' 或 'Generate' 按钮开始生成图片")
    print("5. 等待图片生成完成")
    print("\n如果需要重新生成，可以:")
    print("- 点击清除按钮")
    print("- 重新输入其他提示词")
    print("- 再次点击生成按钮")

if __name__ == "__main__":
    generate_ai_robot()
