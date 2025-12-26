"""
在整个硬盘（除C盘外）搜索CAD图纸并打开
"""

import os
import glob
from datetime import datetime
from actions import ActionHandler

def get_all_drives():
    """获取所有可用的硬盘驱动器（排除C盘）"""
    drives = []
    for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        drive = f"{letter}:\\"
        if os.path.exists(drive) and letter != 'C':  # 排除C盘
            drives.append(drive)
    return drives

def search_cad_files_in_drive(drive, file_extensions=['*.dwg', '*.dxf']):
    """在指定驱动器搜索CAD文件"""
    cad_files = []
    print(f"\n正在搜索 {drive} ...")

    for ext in file_extensions:
        try:
            # 使用glob递归搜索
            pattern = os.path.join(drive, '**', ext)
            files = glob.glob(pattern, recursive=True)

            for file_path in files:
                try:
                    # 获取文件修改时间
                    mod_time = os.path.getmtime(file_path)
                    file_size = os.path.getsize(file_path)
                    cad_files.append({
                        'path': file_path,
                        'mod_time': mod_time,
                        'size': file_size
                    })
                except (OSError, PermissionError) as e:
                    # 跳过无法访问的文件
                    continue

        except (OSError, PermissionError) as e:
            # 跳过无法访问的驱动器或目录
            print(f"  跳过 {drive} 中的某些目录: {e}")
            continue

    return cad_files

def format_file_size(size_bytes):
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"

def find_and_open_latest_cad_all_drives():
    """在整个硬盘搜索并打开最新的CAD图纸"""
    handler = ActionHandler()

    print("=" * 60)
    print("在整个硬盘搜索CAD图纸文件")
    print("=" * 60)

    # 获取所有驱动器
    drives = get_all_drives()
    print(f"\n找到以下驱动器: {', '.join(drives)}")

    all_cad_files = []

    # 在每个驱动器上搜索
    for drive in drives:
        cad_files = search_cad_files_in_drive(drive)
        all_cad_files.extend(cad_files)
        print(f"  在 {drive} 找到 {len(cad_files)} 个CAD文件")

    print("\n" + "=" * 60)
    print(f"总共找到 {len(all_cad_files)} 个CAD文件")
    print("=" * 60)

    if not all_cad_files:
        print("\n未找到任何CAD文件")
        return

    # 按修改时间排序，找到最新的文件
    all_cad_files.sort(key=lambda x: x['mod_time'], reverse=True)

    # 显示最新的10个文件
    print("\n最新的10个CAD文件:")
    print("-" * 60)
    for i, file_info in enumerate(all_cad_files[:10], 1):
        mod_time_str = datetime.fromtimestamp(file_info['mod_time']).strftime('%Y-%m-%d %H:%M:%S')
        size_str = format_file_size(file_info['size'])
        print(f"{i}. {file_info['path']}")
        print(f"   修改时间: {mod_time_str}, 大小: {size_str}")

    # 获取最新的文件
    latest_file = all_cad_files[0]
    latest_path = latest_file['path']
    latest_time = datetime.fromtimestamp(latest_file['mod_time']).strftime('%Y-%m-%d %H:%M:%S')

    print("\n" + "=" * 60)
    print(f"最新的CAD文件: {latest_path}")
    print(f"修改时间: {latest_time}")
    print("=" * 60)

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
            "file_path": latest_path,
            "app_path": autocad_path
        })

        if result.success:
            print(f"\n✓ 成功使用 {autocad_path} 打开文件!")
            print(f"消息: {result.message}")
            opened = True
            break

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
            "file_path": latest_path
        })

        if result2.success:
            print(f"\n✓ 已用默认程序打开文件!")
            print(f"消息: {result2.message}")
        else:
            print(f"\n✗ 无法打开文件")
            print(f"错误: {result2.message}")

if __name__ == "__main__":
    find_and_open_latest_cad_all_drives()
