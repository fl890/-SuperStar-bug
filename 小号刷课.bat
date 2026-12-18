@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set "ISODIR=%~dp0runs\win2"
if not exist "%ISODIR%" mkdir "%ISODIR%"
if not exist "%ISODIR%\config.ini" copy /y "%~dp0config.ini" "%ISODIR%\config.ini" >nul
if not exist "%ISODIR%\resource" xcopy "%~dp0resource" "%ISODIR%\resource" /e /i /q >nul

echo ============================================================
echo   小号刷课窗口 - 只刷视频/文档，不碰章节测验
echo   与主号各自独立目录，可以同时运行，互不覆盖
echo ============================================================
echo.
set /p PHONE=小号手机号: 
if "%PHONE%"=="" (
  echo 手机号不能为空
  pause
  exit /b
)
set /p COURSES=课程ID（多个用英文逗号分隔）: 
if "%COURSES%"=="" (
  echo 课程ID不能为空
  pause
  exit /b
)
set /p SPEED=倍速 1 或 2（直接回车＝2）: 
if "%SPEED%"=="" set SPEED=2
echo.
echo 下面输入密码，不会显示，输完按回车
echo.
cd /d "%ISODIR%"
"%~dp0.venv\Scripts\python.exe" "%~dp0main.py" -u %PHONE% -l %COURSES% -s %SPEED% -j 1 --skip-work
echo.
echo =================== 结束 ===================
echo   本窗口日志：%ISODIR%\chaoxing.log
echo =============================================
pause
