@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
title SuperStar redo quiz
echo ============================================================
echo   补做测验 --redo-finished，一次一章 -j 1
echo   会重做「已保存但未提交」的测验，用 AI 答题并真正提交
echo ============================================================
echo.
echo 接下来：手机号直接回车沿用，然后输入密码，再选课程序号
echo.
".venv\Scripts\python.exe" main.py --redo-finished -j 1
echo.
echo ==================== 结束 ====================
echo   日志：chaoxing.log
pause
