"""
打开Orbit Radio音乐播放器
"""

from actions import ActionHandler

def open_orbit_radio():
    """打开Orbit Radio音乐播放器"""
    handler = ActionHandler()

    print("=" * 60)
    print("打开Orbit Radio音乐播放器")
    print("=" * 60)

    orbit_radio_path = r"C:\Users\Administrator\AppData\Local\Programs\Orbit Radio\Orbit Radio.exe"

    print(f"\n正在打开: {orbit_radio_path}")

    result = handler.execute({
        "_metadata": "do",
        "action": "OpenFile",
        "path": orbit_radio_path
    })

    if result.success:
        print("✓ 成功打开Orbit Radio音乐播放器")
        print(f"消息: {result.message}")
    else:
        print("✗ 打开Orbit Radio音乐播放器失败")
        print(f"错误: {result.message}")

    print("\n" + "=" * 60)
    print("操作完成!")
    print("=" * 60)

if __name__ == "__main__":
    open_orbit_radio()
