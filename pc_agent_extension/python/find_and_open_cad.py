"""
搜索并打开最新的CAD图纸
"""

from actions import ActionHandler

def find_and_open_latest_cad():
    """搜索并打开最新的CAD图纸"""
    handler = ActionHandler()

    print("=" * 60)
    print("步骤1: 搜索CAD图纸文件 (*.dwg)")
    print("=" * 60)

    # 搜索所有DWG文件
    result = handler.execute({
        "_metadata": "do",
        "action": "SearchFile",
        "file_name": "*.dwg",
        "search_path": "C:\\"
    })

    print(f"\n搜索结果: {result.success}")
    print(f"消息: {result.message}")

    if result.success and "找到" in result.message:
        print("\n" + "=" * 60)
        print("步骤2: 尝试用AutoCAD打开文件")
        print("=" * 60)

        # 从搜索结果中提取文件路径
        # 搜索结果格式通常是: "找到 X 个匹配的文件:\n1. 路径 (大小)\n..."
        lines = result.message.split('\n')
        if len(lines) >= 2:
            # 提取第一个文件路径
            first_file_line = lines[1]
            # 格式: "1. c:\path\to\file.dwg (大小)"
            file_path = first_file_line.split('(')[0].strip().split('. ', 1)[1].strip()

            print(f"\n找到文件: {file_path}")

            # 尝试用AutoCAD打开
            # 常见的AutoCAD路径
            autocad_paths = [
                "acad.exe",  # 如果在PATH中
                r"C:\Program Files\Autodesk\AutoCAD 2024\acad.exe",
                r"C:\Program Files\Autodesk\AutoCAD 2023\acad.exe",
                r"C:\Program Files\Autodesk\AutoCAD 2022\acad.exe",
                r"C:\Program Files\Autodesk\AutoCAD 2021\acad.exe",
                r"C:\Program Files\Autodesk\AutoCAD 2020\acad.exe",
            ]

            opened = False
            for autocad_path in autocad_paths:
                result2 = handler.execute({
                    "_metadata": "do",
                    "action": "OpenFileWithApp",
                    "file_path": file_path,
                    "app_path": autocad_path
                })

                if result2.success:
                    print(f"\n✓ 成功使用 {autocad_path} 打开文件!")
                    print(f"消息: {result2.message}")
                    opened = True
                    break

            if not opened:
                print("\n✗ 无法用AutoCAD打开文件")
                print("可能的原因:")
                print("1. AutoCAD未安装")
                print("2. AutoCAD路径不正确")
                print("\n建议:")
                print(f"- 手动用默认程序打开: {file_path}")
                print("- 或者提供正确的AutoCAD安装路径")
    else:
        print("\n" + "=" * 60)
        print("未找到DWG文件，尝试搜索DXF文件")
        print("=" * 60)

        # 搜索DXF文件
        result3 = handler.execute({
            "_metadata": "do",
            "action": "SearchFile",
            "file_name": "*.dxf",
            "search_path": "C:\\"
        })

        print(f"\n搜索结果: {result3.success}")
        print(f"消息: {result3.message}")

        if not result3.success or "未找到" in result3.message:
            print("\n" + "=" * 60)
            print("未找到CAD图纸文件")
            print("=" * 60)
            print("\n建议:")
            print("1. 检查CAD文件是否存储在其他位置")
            print("2. 确认文件格式（.dwg 或 .dxf）")
            print("3. 尝试在特定文件夹中搜索")

if __name__ == "__main__":
    find_and_open_latest_cad()
