@echo off
setlocal
cd /d "%~dp0"
echo === Jarvis: building dist\Jarvis.exe ===

where py >nul 2>nul
if %errorlevel%==0 (
    py -3.12 -m venv .venv 2>nul || py -3 -m venv .venv
) else (
    python -m venv .venv
)
if not exist .venv\Scripts\python.exe (
    echo Could not create the Python environment. Install Python 3.12 from python.org first.
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt "pyinstaller>=6.10,<7" || goto :fail
python assets\make_icon.py || goto :fail
python -m PyInstaller --noconfirm --clean Jarvis.spec || goto :fail
echo.
echo Done. Your app is:  %cd%\dist\Jarvis.exe
echo Double-click it to start Jarvis. Right-click its tray icon to quit.
echo.
pause
exit /b 0

:fail
echo.
echo Build failed. Read the error above.
pause
exit /b 1
