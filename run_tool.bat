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
%PY% riot_tft_account_manager.py
if errorlevel 1 pause
