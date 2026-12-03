@echo off
cd /d "%~dp0"
py -m PyInstaller --noconfirm --clean --windowed --collect-all playwright --name RiotGamingHelper riot_helper.py
echo.
echo EXE nam trong thu muc dist.
pause
