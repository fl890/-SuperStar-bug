@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
cd /d "%~dp0"
title SuperStar AI config check
"%~dp0.venv\Scripts\python.exe" check_ai.py
echo.
echo ============ saved to check_ai_result.txt ============
pause
