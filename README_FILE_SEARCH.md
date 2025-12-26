# PC Agent 文件搜索和打开功能

## 功能概述

PC Agent 新增了两个强大的文件管理功能：

1. **SearchFile** - 在指定路径下搜索文件
2. **OpenFileWithApp** - 使用指定应用程序打开文件

## SearchFile 功能

### 功能描述
在指定路径下递归搜索文件，支持文件名通配符和文件类型过滤。

### 参数说明
- `file_name` (必需): 要搜索的文件名，支持通配符（如 `*.txt`、`report.pdf`、`设计图纸.dwg`）
- `search_path` (可选): 搜索路径，默认为 `C:\`
- `file_type` (可选): 文件类型过滤，如 `*.pdf`、`*.dwg`

### 使用示例

#### 示例1: 搜索所有PDF文件
```json
{
  "_metadata": "do",
  "action": "SearchFile",
  "file_name": "*.pdf",
  "search_path": "C:\\"
}
```

#### 示例2: 搜索特定文件
```json
{
  "_metadata": "do",
  "action": "SearchFile",
  "file_name": "config.py",
  "search_path": "C:\\Users\\Administrator\\Desktop\\trae agent"
}
```

#### 示例3: 搜索设计图纸
```json
{
  "_metadata": "do",
  "action": "SearchFile",
  "file_name": "*.dwg",
  "search_path": "D:\\Documents"
}
```

### 返回结果
- 成功时返回找到的文件列表，包含文件路径和大小信息
- 未找到文件时返回提示信息

## OpenFileWithApp 功能

### 功能描述
使用指定的应用程序打开文件，适用于需要用特定软件打开特定类型文件的场景。

### 参数说明
- `file_path` (必需): 文件的完整路径
- `app_path` (必需): 应用程序的完整路径或可执行文件名

### 使用示例

#### 示例1: 使用记事本打开文本文件
```json
{
  "_metadata": "do",
  "action": "OpenFileWithApp",
  "file_path": "C:\\Users\\Administrator\\Desktop\\test.txt",
  "app_path": "notepad.exe"
}
```

#### 示例2: 使用Photoshop打开设计文件
```json
{
  "_metadata": "do",
  "action": "OpenFileWithApp",
  "file_path": "C:\\Users\\Desktop\\design.psd",
  "app_path": "C:\\Program Files\\Adobe\\Photoshop\\Photoshop.exe"
}
```

#### 示例3: 使用AutoCAD打开图纸
```json
{
  "_metadata": "do",
  "action": "OpenFileWithApp",
  "file_path": "C:\\Documents\\设计图纸.dwg",
  "app_path": "C:\\Program Files\\Autodesk\\AutoCAD\\acad.exe"
}
```

## 组合使用示例

### 场景1: 搜索设计图纸并用AutoCAD打开
```python
# 步骤1: 搜索DWG文件
result1 = handler.execute({
    "_metadata": "do",
    "action": "SearchFile",
    "file_name": "*.dwg",
    "search_path": "D:\\Documents"
})

# 步骤2: 如果找到文件，用AutoCAD打开
if result1.success:
    file_path = extract_file_path(result1.message)
    result2 = handler.execute({
        "_metadata": "do",
        "action": "OpenFileWithApp",
        "file_path": file_path,
        "app_path": "C:\\Program Files\\Autodesk\\AutoCAD\\acad.exe"
    })
```

### 场景2: 使用PC Agent自动执行
```python
from pc_agent import PCAgent
from pc_agent.model import ModelConfig

agent = PCAgent(model_config)
agent.run("搜索所有PDF文件并用默认程序打开")
agent.run("在D盘搜索设计图纸.dwg并用AutoCAD打开")
```

## 实际应用场景

### 1. 设计图纸管理
- 搜索所有DWG/DXF格式的图纸文件
- 使用AutoCAD或其他CAD软件打开找到的图纸

### 2. 文档管理
- 搜索特定类型的文档（PDF、Word、Excel）
- 用相应的办公软件打开文档

### 3. 图片管理
- 搜索特定格式的图片文件（PSD、AI、SVG）
- 用Photoshop、Illustrator等专业软件打开

### 4. 代码管理
- 搜索特定编程语言的源代码文件
- 用指定的IDE或编辑器打开

## 常用应用程序路径参考

### Windows系统应用
- 记事本: `notepad.exe`
- 画图: `mspaint.exe`
- 浏览器: `chrome.exe`、`firefox.exe`、`edge.exe`

### 专业软件（需要根据实际安装路径调整）
- AutoCAD: `C:\Program Files\Autodesk\AutoCAD\acad.exe`
- Photoshop: `C:\Program Files\Adobe\Photoshop\Photoshop.exe`
- Illustrator: `C:\Program Files\Adobe\Illustrator\Illustrator.exe`
- Microsoft Word: `C:\Program Files\Microsoft Office\Office16\WINWORD.EXE`

## 注意事项

1. **路径格式**: Windows路径需要使用双反斜杠 `\\` 或原始字符串 `r"C:\path"`
2. **应用程序路径**: 如果应用程序在系统PATH中，可以直接使用可执行文件名（如 `notepad.exe`）
3. **文件权限**: 确保对搜索路径和目标文件有读取权限
4. **性能考虑**: 在大范围搜索（如整个C盘）时可能需要较长时间
5. **通配符支持**: 支持标准通配符 `*`（匹配任意字符）和 `?`（匹配单个字符）

## 测试

运行测试脚本验证功能：
```bash
python pc_agent/test_file_search.py
```

运行示例脚本查看使用方法：
```bash
python pc_agent/example_file_search.py
```

## 技术实现

- 使用Python的 `glob` 模块进行文件搜索
- 使用 `os.startfile` 或 `subprocess.Popen` 打开文件
- 支持递归搜索和文件大小格式化显示
- 完善的错误处理和用户友好的提示信息

## 更新日志

### 2025-01-XX
- 新增 SearchFile 功能：支持文件名通配符和路径搜索
- 新增 OpenFileWithApp 功能：支持指定应用程序打开文件
- 更新系统提示词，添加新功能说明
- 添加完整的测试和示例代码
