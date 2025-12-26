"""
自动打开Chrome浏览器的无忧行插件
"""

from actions import ActionHandler

def open_wuxing_extension():
    """打开Chrome浏览器的无忧行插件"""
    handler = ActionHandler()

    print("=" * 60)
    print("打开Chrome浏览器的无忧行插件")
    print("=" * 60)

    # 1. 打开Chrome扩展管理页面
    print("\n步骤1: 打开Chrome扩展管理页面...")
    
    result1 = handler.execute({
        "_metadata": "do",
        "action": "OpenURL",
        "url": "chrome://extensions/"
    })

    if result1.success:
        print("✓ 成功打开Chrome扩展管理页面")
        print(f"消息: {result1.message}")
    else:
        print("✗ 打开Chrome扩展管理页面失败")
        print(f"错误: {result1.message}")
        return

    # 2. 尝试打开无忧行插件的详情页面（如果知道插件ID）
    print("\n步骤2: 提示手动操作...")

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. Chrome浏览器已打开")
    print("2. 扩展管理页面已打开")
    print("3. 在扩展管理页面中，您可以:")
    print("   - 找到'无忧行'插件")
    print("   - 点击插件的详细信息")
    print("   - 或者点击浏览器工具栏上的插件图标来使用")
    print("\n4. 如果插件已启用，您可以直接在浏览器工具栏点击插件图标")

if __name__ == "__main__":
    open_wuxing_extension()
