## 计划：集成 OpenSkills 与技能库

用户希望克隆 `numman-ali/openskills` 并将技能安装到 `pc_agent` 插件中。鉴于 `openskills` 本身是一个 Node.js 管理工具，而当前环境为 Python，我将采取“本地克隆 + Python 原生加载器”的方案，确保不依赖 Node.js 也能使用技能。

### 1. 克隆仓库
- 使用 `git clone` 将 `numman-ali/openskills` 克隆到 `external/openskills`（作为参考与工具源）。
- 额外克隆 `anthropics/skills` 到 `external/anthropic_skills`（这是标准技能库的实际来源），确保有实质性的技能可供安装。

### 2. 实现 Python 版技能管理器 (`SkillManager`)
- 创建 `pc_agent/skill_manager.py`，实现以下功能：
  - **加载技能**：扫描本地 `skills/` 目录下的 Markdown 文件。
  - **解析技能**：读取技能描述与指令。
  - **安装技能**：将 `external/` 目录下的技能文件复制到插件的 `skills/` 目录。

### 3. 集成到动作处理器 (`ActionHandler`)
- 新增/更新动作：
  - `ListSkills`：列出已安装的技能。
  - `ReadSkill`：读取指定技能的详细指令（供模型学习使用）。
  - `InstallSkill`：从外部仓库导入技能。
- 移除对 `openskills` CLI 命令的强依赖，改为优先使用内置的 `SkillManager`。

### 4. 执行安装
- 自动运行脚本，将 `anthropics/skills` 中的常用技能（如 `filesystem`, `computer` 等，如果有）复制到 `pc_agent/skills/`，完成“把这些SKILLS都装在插件下”的需求。

### 5. 验证
- 运行测试脚本，列出并读取一个已安装的技能，确保内容能被正确加载。

## 交付物
- `external/openskills` & `external/anthropic_skills`：源代码仓库。
- `pc_agent/skills/`：已安装的技能文件库。
- `pc_agent/skill_manager.py`：Python 实现的技能加载器。
- 更新后的 `handler.py`：支持技能相关动作。