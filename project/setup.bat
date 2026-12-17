@echo off
setlocal
cd /d "%~dp0"
set "PY=py -3"
py -3 -c "import sys;sys.exit(sys.version_info < (3,10))" >nul 2>&1
if errorlevel 1 set "PY=python"
%PY% -c "import sys;sys.exit(sys.version_info < (3,10))" >nul 2>&1
if errorlevel 1 (
 echo Install Python 3.12 from python.org and enable Add Python to PATH.
 goto fail
)
if not exist ".venv\Scripts\python.exe" (
 %PY% -m venv .venv || goto fail
)
set "V=.venv\Scripts\python.exe"
"%V%" -m pip install -r requirements.txt || goto fail
if not exist ".env" copy /Y .env.example .env >nul
"%V%" manage.py migrate || goto fail
"%V%" manage.py seed_demo || goto fail
"%V%" manage.py check || goto fail
echo CampusFix is ready. Run start.bat.
pause
exit /b 0
:fail
echo Setup failed. Check Python, permissions and internet access.
pause
exit /b 1
