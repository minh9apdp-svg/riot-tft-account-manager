@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PY="
where py >nul 2>nul && set "PY=py"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
  echo Chua tim thay Python. Hay cai Python 3 tu https://www.python.org/downloads/windows/
  echo va tich "Add Python to PATH" khi cai.
  pause
  exit /b 1
)
echo Dang cai PyInstaller...
%PY% -m pip install --upgrade pyinstaller
if errorlevel 1 (echo Cai PyInstaller that bai. & pause & exit /b 1)
echo Dang dong goi EXE...
%PY% -m PyInstaller --onefile --windowed --clean --name RiotTFTAccountManager riot_tft_account_manager.py
if errorlevel 1 (echo Dong goi that bai. & pause & exit /b 1)
echo.
echo Xong! File EXE nam o: %~dp0dist\RiotTFTAccountManager.exe
echo Ban co the nhap dup file nay de chay, khong can cai Python.
pause
