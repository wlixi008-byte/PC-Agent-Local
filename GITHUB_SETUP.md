# GitHub 发布指南

## 📤 推送到 GitHub

### 步骤 1: 在 GitHub 上创建新仓库

1. 登录 GitHub
2. 点击右上角的 "+" 号，选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `pc_agent` (或你喜欢的名称)
   - **Description**: `AI-powered PC automation tool - 智能个人电脑管理助手`
   - **Visibility**: 选择 Public 或 Private
   - **不要**勾选 "Initialize this repository with a README"（因为我们已经有了）
4. 点击 "Create repository"

### 步骤 2: 添加远程仓库并推送

在项目目录下执行以下命令（将 `YOUR_USERNAME` 替换为你的 GitHub 用户名）：

```bash
# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/pc_agent.git

# 或者使用 SSH（如果你配置了 SSH 密钥）
# git remote add origin git@github.com:YOUR_USERNAME/pc_agent.git

# 推送代码到 GitHub
git branch -M main
git push -u origin main
```

### 步骤 3: 验证

访问你的 GitHub 仓库页面，确认所有文件都已成功上传。

## 🔄 后续更新

当你修改代码后，使用以下命令更新 GitHub：

```bash
# 添加修改的文件
git add .

# 提交更改
git commit -m "描述你的更改"

# 推送到 GitHub
git push
```

## 📝 可选：添加 GitHub Actions

如果你想添加 CI/CD 或其他自动化流程，可以在 `.github/workflows/` 目录下创建 workflow 文件。

## 🎉 完成！

现在你的 PC Agent 项目已经成功发布到 GitHub 了！

