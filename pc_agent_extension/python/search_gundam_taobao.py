"""
在浏览器上打开淘宝网站并搜索100元以内的高达
"""

from actions import ActionHandler

def search_gundam_on_taobao():
    """在淘宝上搜索100元以内的高达"""
    handler = ActionHandler()

    print("=" * 60)
    print("在淘宝搜索100元以内的高达")
    print("=" * 60)

    # 1. 搜索"100元以内的高达"
    print("\n步骤1: 搜索'100元以内的高达'...")
    taobao_search_url = "https://s.taobao.com/search?q=100元以内的高达"

    result1 = handler.execute({
        "_metadata": "do",
        "action": "OpenURL",
        "url": taobao_search_url
    })

    if result1.success:
        print("✓ 成功打开淘宝搜索页面")
        print(f"消息: {result1.message}")
    else:
        print("✗ 打开淘宝搜索页面失败")
        print(f"错误: {result1.message}")
        return

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. 浏览器已打开淘宝网站并搜索'100元以内的高达'")
    print("2. 您也可以直接访问以下链接:")
    print("   https://s.taobao.com/search?q=100元以内的高达")

if __name__ == "__main__":
    search_gundam_on_taobao()
