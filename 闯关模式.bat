@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
title SuperStar 闯关模式 -j 1

echo ============================================================
echo   闯关模式：一次只跑一个章节（-j 1）
echo   上一章的章节检测提交后，下一章才会解锁
echo ============================================================
echo.
echo 接下来：手机号 - 密码 - 从课程列表里选课
echo.

"%~dp0.venv\Scripts\python.exe" "%~dp0main.py" -j 1 %*

echo.
echo ==================== 结束 ====================
echo   日志：chaoxing.log
echo =============================================
pause
