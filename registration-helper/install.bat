@echo off
cd /d "%~dp0"
py -m pip install --upgrade pip
py -m pip install playwright pyinstaller
py -m playwright install chromium
echo.
echo Cai dat hoan tat. Chay run.bat de mo tool.
pause
