@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set "PYEXE="
if exist ".venv\Scripts\python.exe" set "PYEXE=.venv\Scripts\python.exe"
if not defined PYEXE if exist "D:\Python3.13\python.exe" set "PYEXE=D:\Python3.13\python.exe"
if not defined PYEXE set "PYEXE=python"

echo ============================================================
echo   窗口不会闪退，报错会停在这里
echo   什么都不带 = 交互式运行；也可以带参数，例如：
echo     run_console.bat -u 手机号 -p 密码 -l 课程ID
echo ============================================================
echo.

"%PYEXE%" main.py %*

echo.
echo ============================================================
echo   程序已结束。若上方有 ERROR，那就是失败原因。
echo   完整日志：chaoxing.log
echo ============================================================
pause
