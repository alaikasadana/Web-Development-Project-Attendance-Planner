@echo off
rem Double-click to run this project. All 30 projects share one "venv" folder.
cd /d "%~dp0"
if not exist "..\venv\Scripts\python.exe" (
  echo First run: creating the Python environment. This takes a minute...
  python -m venv "..\venv"
)
if not exist "..\venv\Scripts\python.exe" (
  echo Python was not found. Install it from python.org and tick "Add to PATH".
  pause
  exit /b 1
)
"..\venv\Scripts\python.exe" -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
  echo Could not install the packages. Check your internet connection and try again.
  pause
  exit /b 1
)
start "" /min cmd /c "timeout /t 4 >nul & start http://127.0.0.1:8000/"
echo Press Ctrl+C in this window to stop the project.
"..\venv\Scripts\python.exe" manage.py runserver
pause
