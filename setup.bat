@echo off
REM Android USB Screen Viewer - Setup Helper
REM This script helps with initial setup

setlocal enabledelayedexpansion

title Android USB Screen Viewer - Setup Helper

cls
echo.
echo ===================================================
echo   Android USB Screen Viewer - Setup Assistant
echo ===================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed!
    echo.
    echo Please install Python 3.11+ from:
    echo   https://www.python.org/downloads/
    echo.
    echo Make sure to:
    echo   1. Check "Add Python to PATH"
    echo   2. Restart this script
    echo.
    pause
    exit /b 1
)

echo [OK] Python installed
python --version
echo.

REM Install requirements
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] Dependencies installed
echo.

REM Check for ADB
echo Checking for ADB...
adb version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] ADB not found in PATH
    echo.
    echo Download ADB from:
    echo   https://developer.android.com/tools/releases/platform-tools
    echo.
    echo Or install with:
    echo   pip install platformtools
    echo.
) else (
    echo [OK] ADB found
    adb version | findstr /R "Android Debug Bridge"
)
echo.

REM Check for scrcpy
echo Checking for scrcpy...
scrcpy --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] scrcpy not found in PATH
    echo.
    echo Download scrcpy from:
    echo   https://github.com/Genymobile/scrcpy/releases
    echo.
    echo Or install with Chocolatey:
    echo   choco install scrcpy
    echo.
) else (
    echo [OK] scrcpy found
    scrcpy --version
)
echo.

REM Ready to run
echo ===================================================
echo   Setup Complete!
echo ===================================================
echo.
echo To start the application, run:
echo   python main.py
echo.
echo Or double-click: main.py
echo.
pause
