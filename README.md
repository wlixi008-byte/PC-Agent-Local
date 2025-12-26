# PC Agent

一个基于 AI 的智能个人电脑管理助手，可以通过自然语言指令自动化执行各种 PC 操作任务。

## ✨ 功能特性

### 核心功能
- 🤖 **智能任务理解**：使用 AI 模型理解自然语言任务描述
- 🎯 **自动化操作**：自动执行应用程序控制、文件管理、系统设置等操作
- 💾 **记忆管理**：保存任务历史，提供上下文记忆功能
- 🔧 **技能系统**：支持安装和使用 OpenSkills 技能扩展

### 支持的操作

#### 应用程序控制
- 打开/关闭应用程序
- 文本输入（支持在指定窗口中输入）
- 窗口管理（激活、最小化、移动、调整大小）

#### 浏览器控制
- 打开浏览器
- 搜索内容
- 访问指定网页

#### 系统管理
- 电源控制（关机、重启、睡眠）
- 屏幕亮度调节
- 音量控制（设置音量、静音）
- WiFi/蓝牙开关
- 电源计划设置

#### 文件管理
- 打开文件资源管理器
- 搜索文件
- 创建/删除/复制/移动文件
- 使用指定应用打开文件

#### 其他功能
- 截图（全屏、活动窗口、区域截图）
- 剪贴板操作
- 系统通知
- 文件归档（压缩/解压）
- Office 文档操作（需安装 Microsoft Office）
- 音频设备管理

## 📋 系统要求

- Windows 10/11
- Python 3.8+
- 支持 OpenAI API 兼容接口的 AI 模型服务

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置模型

PC Agent 需要连接到一个支持 OpenAI API 格式的模型服务。你可以：

- 使用本地部署的模型服务（如 Ollama、vLLM 等）
- 使用 OpenAI API
- 使用其他兼容 OpenAI API 的服务

### 3. 运行 Agent

```bash
python main.py "打开记事本并输入 Hello World" --base-url http://localhost:8000/v1 --api-key your-api-key
```

### 命令行参数

- `task`: 任务描述（自然语言）
- `--base-url`: 模型 API 基础 URL（默认：`http://localhost:8000/v1`）
- `--api-key`: API 密钥（可选）
- `--model`: 模型名称（默认：`gpt-3.5-turbo`）
- `--lang`: 语言（`cn` 或 `en`，默认：`cn`）
- `--verbose`: 启用详细输出

## 📖 使用示例

### 💡 推荐使用方式：IDE 集成

**最佳实践是将 PC Agent 作为 IDE 插件使用，将 IDE 本身当作 Agent 的交互界面。**

#### 为什么推荐 IDE 集成？

1. **快速迭代**：在 IDE 中直接打开项目，通过 AI 助手（如 Cursor、GitHub Copilot Chat、Claude Desktop 等）给命令，即可快速使用和迭代
2. **无缝集成**：将 IDE 当成 Agent，PC Agent 作为插件，实现开发与自动化的一体化
3. **持续优化**：在使用过程中，AI 助手可以：
   - 根据使用反馈自动优化代码
   - 添加新功能
   - 修复问题
   - 改进用户体验
4. **越用越好用**：每次使用都会产生新的需求和改进点，AI 助手可以立即帮你实现，形成正向循环

#### IDE 集成使用步骤

1. **在 IDE 中打开项目**
   ```bash
   # 使用 Cursor、VS Code、PyCharm 等 IDE 打开项目目录
   code .  # VS Code
   # 或直接拖拽文件夹到 IDE
   ```

2. **配置 AI 助手**
   - 确保 IDE 中已配置 AI 助手（Cursor 内置、VS Code 安装 Copilot Chat 等）
   - 在 IDE 中设置环境变量或配置文件，指定模型 API 地址

3. **通过 AI 助手使用 PC Agent**
   ```
   在 IDE 的 AI 聊天窗口中输入：
   "帮我执行：打开浏览器并搜索 Python 教程"
   
   或者：
   "使用 PC Agent 创建一个文件 test.txt，内容为 Hello World"
   ```

4. **自动迭代优化**
   - 使用过程中发现问题？直接告诉 AI 助手："这个功能有问题，帮我修复"
   - 想要新功能？告诉 AI 助手："添加一个批量重命名文件的功能"
   - AI 助手会直接修改代码，你只需要测试和确认

#### 典型工作流

```
1. 在 IDE 中打开项目
   ↓
2. 通过 AI 助手给命令："帮我打开浏览器搜索天气"
   ↓
3. AI 助手调用 PC Agent 执行任务
   ↓
4. 使用过程中发现需要改进
   ↓
5. 告诉 AI 助手："优化一下，添加错误重试机制"
   ↓
6. AI 助手自动修改代码
   ↓
7. 测试新功能，继续使用和迭代
```

这种方式让 PC Agent 成为一个"活"的工具，在使用中不断进化，越用越好用！

### 基础示例（命令行方式）

```bash
# 打开浏览器并搜索
python main.py "打开浏览器并搜索 Python 教程" --base-url http://localhost:8000/v1

# 创建文件
python main.py "在桌面创建一个名为 test.txt 的文件，内容为 Hello World"

# 调整系统设置
python main.py "将屏幕亮度设置为 80，音量设置为 50"
```

### 编程方式使用

```python
from agent import PCAgent
from model import ModelConfig

# 配置模型
model_config = ModelConfig(
    base_url="http://localhost:8000/v1",
    api_key="your-api-key",
    model="gpt-3.5-turbo"
)

# 创建 Agent
agent = PCAgent(model_config=model_config)

# 执行任务
result = agent.run("打开记事本并输入 Hello World")
print(result)
```

## 🏗️ 项目结构

```
pc_agent/
├── agent.py              # 主 Agent 类
├── main.py               # 命令行入口
├── config.py             # 配置和系统提示词
├── memory_manager.py     # 记忆管理
├── model/                # 模型客户端
│   └── client.py
├── actions/              # 操作处理器
│   ├── handler.py        # 主处理器
│   ├── window_ops.py     # 窗口操作
│   ├── clipboard_ops.py  # 剪贴板操作
│   ├── screenshot_ops.py # 截图操作
│   ├── system_ops.py     # 系统操作
│   ├── network_ops.py    # 网络操作
│   ├── notify_ops.py     # 通知操作
│   ├── archive_ops.py    # 归档操作
│   ├── office_ops.py     # Office 操作
│   ├── audio_ops.py      # 音频操作
│   └── openskills_ops.py # OpenSkills 集成
├── skills/               # 技能目录
├── requirements.txt      # Python 依赖
└── README.md            # 本文件
```

## 🔧 技能系统

PC Agent 支持通过 OpenSkills 安装和使用扩展技能。技能可以扩展 Agent 的能力，例如：

- `pptx`: PowerPoint 操作技能
- `xlsx`: Excel 操作技能
- `pdf`: PDF 处理技能
- `browser`: 浏览器自动化技能
- `computer`: 计算机视觉技能

### 使用技能

Agent 会自动检测任务是否需要特定技能，并在需要时：
1. 列出已安装的技能
2. 读取技能文档
3. 根据技能文档执行相应操作

## 📝 注意事项

1. **敏感操作确认**：对于关机、删除文件等敏感操作，系统会自动请求用户确认
2. **文件路径**：请确保提供的文件路径准确无误
3. **应用程序名称**：使用应用程序名称时，不需要包含 `.exe` 后缀
4. **等待时间**：对于需要加载的应用程序，Agent 会自动等待或使用 `Wait` 动作

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- 感谢 Anthropic 提供的 OpenSkills 技能系统
- 感谢所有贡献者的支持

## 📚 相关文档

- [Windows Actions 文档](README_WINDOWS_ACTIONS.md)
- [Camera 功能文档](README_CAMERA.md)
- [File Search 文档](README_FILE_SEARCH.md)
- [Open Skills 文档](README_OPEN_SKILLS.md)

