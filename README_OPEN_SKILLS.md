# OpenSkills 集成说明

## 目标
- 在 PC Agent 中直接安装、读取和同步 OpenSkills 技能

## 先决条件
- 推荐安装 Node.js 与 openskills CLI：
  - `npm i -g openskills`

## 动作
- 安装技能：
  - `{"_metadata":"do","action":"InstallSkill","skill":"anthropics/skills"}`
- 读取技能说明：
  - `{"_metadata":"do","action":"ReadSkill","skill":"pdf"}`
- 同步技能到本地 Markdown：
  - `{"_metadata":"do","action":"SyncSkill","skill":"xlsx","output_path":"C:\\Users\\Me\\Desktop\\xlsx_skill.md"}`

## 说明
- 未检测到 `openskills` CLI 时会返回安装提示而不报错
- 同步的输出文件可作为你的 AGENT.md 或技能说明库使用

