"""
PC Agent 文件搜索和打开功能示例

演示如何使用新增的 SearchFile 和 OpenFileWithApp 功能
"""

from pc_agent import PCAgent
from pc_agent.model import ModelConfig
from pc_agent.actions import ActionHandler, ActionResult


def example_search_file():
    """示例：搜索文件"""
    print("=" * 60)
    print("示例 1: 搜索文件")
    print("=" * 60)
    
    handler = ActionHandler()
    
    # 示例1: 搜索所有PDF文件
    print("\n1. 搜索所有PDF文件:")
    result = handler.execute({
        "_metadata": "do",
        "action": "SearchFile",
        "file_name": "*.pdf",
        "search_path": "C:\\"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")
    
    # 示例2: 搜索特定文件
    print("\n2. 搜索特定文件 (config.py):")
    result = handler.execute({
        "_metadata": "do",
        "action": "SearchFile",
        "file_name": "config.py",
        "search_path": "C:\\Users\\Administrator\\Desktop\\trae agent"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")
    
    # 示例3: 搜索设计图纸文件
    print("\n3. 搜索设计图纸文件 (*.dwg, *.dxf):")
    result = handler.execute({
        "_metadata": "do",
        "action": "SearchFile",
        "file_name": "*.dwg",
        "search_path": "C:\\"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")


def example_open_file_with_app():
    """示例：使用指定应用程序打开文件"""
    print("\n" + "=" * 60)
    print("示例 2: 使用指定应用程序打开文件")
    print("=" * 60)
    
    handler = ActionHandler()
    
    # 示例1: 使用记事本打开文本文件
    print("\n1. 使用记事本打开配置文件:")
    result = handler.execute({
        "_metadata": "do",
        "action": "OpenFileWithApp",
        "file_path": "C:\\Users\\Administrator\\Desktop\\trae agent\\pc_agent\\config.py",
        "app_path": "notepad.exe"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")
    
    # 示例2: 使用浏览器打开HTML文件
    print("\n2. 使用浏览器打开HTML文件:")
    result = handler.execute({
        "_metadata": "do",
        "action": "OpenFileWithApp",
        "file_path": "C:\\Users\\Administrator\\Desktop\\trae agent\\Open-AutoGLM\\docs\\index.html",
        "app_path": "chrome.exe"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")


def example_combined_workflow():
    """示例：组合工作流 - 搜索并打开文件"""
    print("\n" + "=" * 60)
    print("示例 3: 组合工作流 - 搜索并打开文件")
    print("=" * 60)
    
    handler = ActionHandler()
    
    # 步骤1: 搜索设计图纸
    print("\n步骤1: 搜索设计图纸文件")
    result = handler.execute({
        "_metadata": "do",
        "action": "SearchFile",
        "file_name": "*.dwg",
        "search_path": "C:\\"
    })
    print(f"结果: {result.success}")
    print(f"消息: {result.message}")
    
    # 如果找到文件，用AutoCAD打开
    if result.success and "找到" in result.message:
        print("\n步骤2: 使用AutoCAD打开找到的文件")
        # 注意：这里需要根据实际找到的文件路径和AutoCAD安装路径进行调整
        # result = handler.execute({
        #     "_metadata": "do",
        #     "action": "OpenFileWithApp",
        #     "file_path": "实际文件路径",
        #     "app_path": "C:\\Program Files\\Autodesk\\AutoCAD\\acad.exe"
        # })
        print("提示: 请根据实际找到的文件路径和应用程序路径配置OpenFileWithApp参数")


def example_with_agent():
    """示例：使用PC Agent自动完成搜索和打开任务"""
    print("\n" + "=" * 60)
    print("示例 4: 使用PC Agent自动完成搜索和打开任务")
    print("=" * 60)
    
    # 注意：此示例需要配置模型，仅作演示
    print("\n提示: 使用PC Agent自动执行任务:")
    print("agent = PCAgent(model_config)")
    print('agent.run("搜索所有PDF文件并用默认程序打开")')
    print('agent.run("在D盘搜索设计图纸.dwg并用AutoCAD打开")')


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("PC Agent 文件搜索和打开功能示例")
    print("=" * 60)
    
    # 运行示例
    example_search_file()
    example_open_file_with_app()
    example_combined_workflow()
    example_with_agent()
    
    print("\n" + "=" * 60)
    print("所有示例运行完成！")
    print("=" * 60)
    print("\n功能说明:")
    print("1. SearchFile: 在指定路径下搜索文件，支持通配符")
    print("2. OpenFileWithApp: 使用指定应用程序打开文件")
    print("\n使用场景:")
    print("- 搜索设计图纸文件 (*.dwg, *.dxf)")
    print("- 搜索特定类型的文档 (*.pdf, *.docx)")
    print("- 用指定的专业软件打开文件 (如AutoCAD打开DWG文件)")
    print("=" * 60)
