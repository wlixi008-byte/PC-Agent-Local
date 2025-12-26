"""
打开SketchUp应用程序
"""

from actions import ActionHandler

def open_sketchup():
    """打开SketchUp应用程序"""
    handler = ActionHandler()

    print("=" * 60)
    print("打开SketchUp")
    print("=" * 60)

    # 常见的SketchUp安装路径
    sketchup_paths = [
        "SketchUp.exe",  # 如果在PATH中
        r"C:\Program Files\SketchUp\SketchUp 2024\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2023\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2022\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2021\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2020\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2019\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2018\SketchUp.exe",
        r"C:\Program Files\SketchUp\SketchUp 2017\SketchUp.exe",
        r"C:\Program Files (x86)\SketchUp\SketchUp 2024\SketchUp.exe",
        r"C:\Program Files (x86)\SketchUp\SketchUp 2023\SketchUp.exe",
        r"C:\Program Files (x86)\SketchUp\SketchUp 2022\SketchUp.exe",
        r"C:\Program Files (x86)\SketchUp\SketchUp 2021\SketchUp.exe",
        r"C:\Program Files (x86)\SketchUp\SketchUp 2020\SketchUp.exe",
    ]

    print("\n正在尝试打开SketchUp...")

    for sketchup_path in sketchup_paths:
        result = handler.execute({
            "_metadata": "do",
            "action": "OpenFileWithApp",
            "file_path": sketchup_path,
            "app_path": sketchup_path
        })

        if result.success:
            print(f"\n✓ 成功打开SketchUp!")
            print(f"路径: {sketchup_path}")
            print(f"消息: {result.message}")
            return
        else:
            print(f"  尝试 {sketchup_path} 失败")

    print("\n✗ 无法打开SketchUp")
    print("可能的原因:")
    print("1. SketchUp未安装")
    print("2. SketchUp路径不正确")
    print("\n请确认SketchUp已安装，并提供正确的安装路径")

if __name__ == "__main__":
    open_sketchup()
