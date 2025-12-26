"""
打开指定的CAD文件：咸阳艺术大厦总图
"""

from actions import ActionHandler

def open_specific_cad_file():
    """打开咸阳艺术大厦总图文件"""
    handler = ActionHandler()

    # 咸阳艺术大厦总图文件路径
    cad_file_path = r"E:\U盘备份\咸阳艺术大厦\总图加宿舍1205_t8.dwg"

    print("=" * 60)
    print("打开咸阳艺术大厦总图")
    print("=" * 60)
    print(f"\n文件路径: {cad_file_path}")

    # 尝试用AutoCAD打开
    print("\n尝试用AutoCAD打开文件...")

    # 常见的AutoCAD路径
    autocad_paths = [
        "acad.exe",  # 如果在PATH中
        r"C:\Program Files\Autodesk\AutoCAD 2024\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2023\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2022\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2021\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2020\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2019\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2018\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2017\acad.exe",
        r"C:\Program Files\Autodesk\AutoCAD 2016\acad.exe",
    ]

    opened = False
    for autocad_path in autocad_paths:
        result = handler.execute({
            "_metadata": "do",
            "action": "OpenFileWithApp",
            "file_path": cad_file_path,
            "app_path": autocad_path
        })

        if result.success:
            print(f"\n✓ 成功使用 {autocad_path} 打开文件!")
            print(f"消息: {result.message}")
            opened = True
            break
        else:
            print(f"  尝试 {autocad_path} 失败")

    if not opened:
        print("\n✗ 无法用AutoCAD打开文件")
        print("可能的原因:")
        print("1. AutoCAD未安装")
        print("2. AutoCAD路径不正确")
        print("\n尝试用默认程序打开...")

        # 尝试用默认程序打开
        result2 = handler.execute({
            "_metadata": "do",
            "action": "OpenFile",
            "file_path": cad_file_path
        })

        if result2.success:
            print(f"\n✓ 已用默认程序打开文件!")
            print(f"消息: {result2.message}")
        else:
            print(f"\n✗ 无法打开文件")
            print(f"错误: {result2.message}")

if __name__ == "__main__":
    open_specific_cad_file()
