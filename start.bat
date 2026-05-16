@echo off
title AI虚拟女友小雪
echo ================================================
echo    AI虚拟女友小雪 启动中...
echo ================================================
echo.

cd /d "%~dp0"

if not exist ".env" (
    echo [警告] .env 文件不存在，正在创建...
    echo DEEPSEEK_API_KEY= > .env
    echo KIMI_API_KEY= >> .env
    echo OPENAI_API_KEY= >> .env
    echo QWEN_API_KEY= >> .env
    echo.
    echo [提示] 请编辑 .env 文件填入您的 API Key
    echo.
    pause
)

if not exist "config\settings.json" (
    echo [错误] 配置文件不存在！
    pause
    exit /b 1
)

echo [启动] 正在启动 AI虚拟女友小雪...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo [错误] 程序异常退出
    pause
)

echo.
echo 按任意键退出...
pause >nul