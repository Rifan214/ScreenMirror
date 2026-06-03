#!/bin/bash
# Android USB Screen Viewer - Setup Helper (for Linux/macOS)

echo ""
echo "==================================================="
echo "  Android USB Screen Viewer - Setup Assistant"
echo "==================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed!"
    echo ""
    echo "Please install Python 3.11+ from:"
    echo "  https://www.python.org/downloads/"
    echo ""
    exit 1
fi

echo "[OK] Python installed"
python3 --version
echo ""

# Install requirements
echo "Installing Python dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi
echo "[OK] Dependencies installed"
echo ""

# Check for ADB
echo "Checking for ADB..."
if ! command -v adb &> /dev/null; then
    echo "[WARNING] ADB not found in PATH"
    echo ""
    echo "Download ADB from:"
    echo "  https://developer.android.com/tools/releases/platform-tools"
    echo ""
else
    echo "[OK] ADB found"
    adb version | head -n 1
fi
echo ""

# Check for scrcpy
echo "Checking for scrcpy..."
if ! command -v scrcpy &> /dev/null; then
    echo "[WARNING] scrcpy not found in PATH"
    echo ""
    echo "Install scrcpy with:"
    echo "  brew install scrcpy  (macOS)"
    echo "  sudo apt install scrcpy  (Ubuntu/Debian)"
    echo ""
else
    echo "[OK] scrcpy found"
    scrcpy --version
fi
echo ""

# Ready to run
echo "==================================================="
echo "  Setup Complete!"
echo "==================================================="
echo ""
echo "To start the application, run:"
echo "  python3 main.py"
echo ""
