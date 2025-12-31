@echo off
chcp 65001 >nul
title PC Agent - FunctionGemma Local
cd /d "%~dp0"

echo [信息] 正在检查环境...
if not exist "venv312\Scripts\activate.bat" (
    echo [错误] 未找到虚拟环境 venv312。请确认是否已正确安装。
    pause
    exit /b
)

echo [信息] 正在激活 Python 3.12 虚拟环境...
call venv312\Scripts\activate.bat

echo [信息] 正在启动 Agent (CPU 模式)...
echo [提示] 首次加载模型可能需要 1-2 分钟，请耐心等待...
echo ---------------------------------------------------

python main_local.py

if %errorlevel% neq 0 (
    echo.
    echo [错误] 程序异常退出 (代码: %errorlevel%)
)

echo.
echo [信息] 程序已结束。
pause
