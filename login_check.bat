@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
cd /d "%~dp0"
title SuperStar login check
echo Enter your chaoxing PHONE number and press Enter.
echo.
set /p PHONE=Phone: 
"%~dp0.venv\Scripts\python.exe" login_check.py -u %PHONE%
echo.
echo ============ Result saved to login_check_result.txt ============
pause
