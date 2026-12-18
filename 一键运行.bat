@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set "PY=%~dp0.venv\Scripts\python.exe"
title SuperStar 一键运行

if not exist "%PY%" (
  echo 还没安装依赖，请先双击 install.bat
  pause
  exit /b
)
if not exist "%~dp0config.ini" (
  copy /y "%~dp0config_template.ini" "%~dp0config.ini" >nul
  echo 已生成 config.ini，请按 README 填写题库 / 大模型配置
  echo.
)

:menu
cls
echo ============================================================
echo                    SuperStar 一键运行
echo ============================================================
echo.
echo   1  开始学习       串行 -j 1，视频/文档 + 章节测验（AI 答题提交）
echo   2  只刷视频/文档  --skip-work，跳过章节测验
echo   3  补做章节测验   --redo-finished -j 1（重做已保存未提交的）
echo   4  小号刷课       独立目录 runs\win2，只刷视频/文档
echo   5  多账号管理     accounts.bat（查看/添加/运行多个账号）
echo   6  检测 AI 配置   check_ai.py
echo   7  检测登录       login_check.py
echo   0  退出
echo.
echo ============================================================
set "CH="
set /p CH=输入序号后回车: 
if "%CH%"=="1" goto learn
if "%CH%"=="2" goto video
if "%CH%"=="3" goto redo
if "%CH%"=="4" goto small
if "%CH%"=="5" goto accounts
if "%CH%"=="6" goto checkai
if "%CH%"=="7" goto loginchk
if "%CH%"=="0" exit /b
goto menu

:learn
echo.
echo [开始学习] 串行 -j 1  ·  接下来输手机号、密码、选课
echo.
"%PY%" "%~dp0main.py" -j 1
goto done

:video
echo.
echo [只刷视频/文档] -j 1 --skip-work
echo.
"%PY%" "%~dp0main.py" -j 1 --skip-work
goto done

:redo
echo.
echo [补做章节测验] -j 1 --redo-finished
echo.
"%PY%" "%~dp0main.py" -j 1 --redo-finished
goto done

:small
echo.
echo [小号刷课] 独立目录 runs\win2，只刷视频/文档
echo.
set "PHONE="
set /p PHONE=小号手机号: 
if "%PHONE%"=="" goto small
set "COURSES="
set /p COURSES=课程ID（多个用英文逗号）: 
if "%COURSES%"=="" goto small
set "SPEED="
set /p SPEED=倍速 1 或 2（直接回车＝2）: 
if "%SPEED%"=="" set "SPEED=2"
set "ISODIR=%~dp0runs\win2"
if not exist "%ISODIR%" mkdir "%ISODIR%"
if not exist "%ISODIR%\config.ini" copy /y "%~dp0config.ini" "%ISODIR%\config.ini" >nul
if not exist "%ISODIR%\resource" xcopy "%~dp0resource" "%ISODIR%\resource" /e /i /q >nul
pushd "%ISODIR%"
"%PY%" "%~dp0main.py" -u %PHONE% -l %COURSES% -s %SPEED% -j 1 --skip-work
popd
goto done

:accounts
echo.
"%PY%" "%~dp0accounts.py" list
echo.
echo 常用：accounts.bat add 名称 -u 手机号 -c 课程ID --mode chapters --skip-work --speed 2 --jobs 1
echo       accounts.bat run
echo.
"%PY%" "%~dp0accounts.py" run
goto done

:checkai
echo.
"%PY%" "%~dp0check_ai.py"
goto done

:loginchk
echo.
set "PHONE="
set /p PHONE=要检测的手机号: 
"%PY%" "%~dp0login_check.py" -u %PHONE%
goto done

:done
echo.
echo ====================== 结束 ======================
echo   日志：chaoxing.log    （按任意键回菜单）
echo ================================================
pause >nul
goto menu
