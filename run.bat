@echo off
setlocal
cd /d "%~dp0"

echo ==================================================
echo Starting Social Media Depression Detection...
echo ==================================================

if exist "..\..\.venv\Scripts\python.exe" (
    echo Using workspace virtual environment...
    set "PYTHON_EXE=..\..\.venv\Scripts\python.exe"
) else if not exist "venv" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Python is not installed or not in your PATH.
        pause
        exit /b 1
    )
    call venv\Scripts\activate.bat
    echo Installing requirements...
    pip install -r requirements.txt
    set "PYTHON_EXE=venv\Scripts\python.exe"
) else (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
    set "PYTHON_EXE=venv\Scripts\python.exe"
)

echo.
echo ==================================================
echo Initializing ML models & clinical screening engine...
echo Please wait 15-20 seconds for modules to load.
echo ==================================================
echo.

powershell -Command "Start-Sleep -Seconds 3; Start-Process 'http://127.0.0.1:5000/'" >nul 2>&1

"%PYTHON_EXE%" app.py
if errorlevel 1 (
    echo.
    echo ERROR: Application stopped or failed to start.
)

pause

