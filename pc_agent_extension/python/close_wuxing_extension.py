"""
关闭Chrome浏览器的无忧行插件
"""

from actions import ActionHandler

def close_wuxing_extension():
    """关闭Chrome浏览器的无忧行插件"""
    handler = ActionHandler()

    print("=" * 60)
    print("关闭Chrome浏览器的无忧行插件")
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

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. Chrome扩展管理页面已打开")
    print("2. 请按照以下步骤关闭无忧行插件:")
    print("   a. 在扩展管理页面中找到'无忧行'插件")
    print("   b. 点击插件卡片右上角的开关按钮")
    print("   c. 确认开关已关闭（变为灰色）")
    print("\n3. 或者，如果您想完全移除插件:")
    print("   a. 点击插件卡片上的'详细信息'按钮")
    print("   b. 点击'移除'按钮")
    print("   c. 确认移除")
    print("\n4. 关闭插件后，您可以:")
    print("   - 刷新当前网页以使更改生效")
    print("   - 或者重新打开浏览器")

if __name__ == "__main__":
    close_wuxing_extension()
