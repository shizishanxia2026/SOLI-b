@echo off
echo ========================================
echo 固定资产折旧摊销计算器
echo ========================================
echo.

echo [检查Python环境...]
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.7或更高版本
    echo 下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [Python环境正常]
echo.

echo [检查依赖包...]
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [安装依赖包...]
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖包安装失败
        echo 请尝试手动运行: python -m pip install flask
        echo.
        pause
        exit /b 1
    )
)

echo [依赖包已就绪]
echo.

echo [启动应用...]
echo 应用将在浏览器中打开，地址: http://localhost:5000
echo 按 Ctrl+C 可停止服务
echo.

start http://localhost:5000

python app.py
