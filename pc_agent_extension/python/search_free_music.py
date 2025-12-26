"""
在浏览器上搜索免费的互联网音乐播放
"""

from actions import ActionHandler

def search_free_music_player():
    """搜索免费的互联网音乐播放"""
    handler = ActionHandler()

    print("=" * 60)
    print("搜索免费的互联网音乐播放")
    print("=" * 60)

    # 1. 在搜索引擎搜索"免费的互联网音乐播放"
    print("\n步骤1: 在搜索引擎搜索'免费的互联网音乐播放'...")
    
    # 使用百度搜索
    baidu_search_url = "https://www.baidu.com/s?wd=免费的互联网音乐播放"

    result1 = handler.execute({
        "_metadata": "do",
        "action": "OpenURL",
        "url": baidu_search_url
    })

    if result1.success:
        print("✓ 成功打开百度搜索页面")
        print(f"消息: {result1.message}")
    else:
        print("✗ 打开百度搜索页面失败")
        print(f"错误: {result1.message}")
        return

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)
    print("\n提示:")
    print("1. 浏览器已打开百度搜索'免费的互联网音乐播放'")
    print("2. 您可以查看搜索结果，找到合适的免费音乐播放器")
    print("3. 常见的免费音乐播放器包括:")
    print("   - 网易云音乐")
    print("   - QQ音乐")
    print("   - 酷狗音乐")
    print("   - 酷我音乐")
    print("   - 千千音乐")
    print("\n4. 您也可以直接访问以下链接:")
    print("   https://www.baidu.com/s?wd=免费的互联网音乐播放")

if __name__ == "__main__":
    search_free_music_player()
