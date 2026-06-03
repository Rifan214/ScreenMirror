# ScreenMirror

Open-source Android screen mirroring and device control application built with Python, PyQt5, ADB, and scrcpy.

ScreenMirror is a desktop application for Windows that helps you mirror an Android device, send control commands, capture screenshots, and record the screen from your computer. It exists to make Android device management simpler for learning, experimentation, and everyday development workflows. The project is open source and is currently in early development, so it should be treated as a work in progress rather than a finished product.

## Features

- Android device detection via ADB
- Android screen mirroring via scrcpy
- Device control commands
- Screenshot capture
- Screen recording
- Real-time device communication and monitoring
- USB and wireless ADB connection support
- File push, pull, and APK installation

## Technology Stack

| Technology | Purpose |
| ---------- | ------- |
| Python | Core application language |
| PyQt5 | Desktop user interface |
| ADB | Device detection, control, and file operations |
| scrcpy | Screen mirroring and recording |
| PyInstaller | Packaging the application into a standalone executable |

## Requirements

- Windows 10 or Windows 11
- Python 3.11+
- Android device
- USB cable
- USB Debugging enabled
- ADB
- scrcpy

## Installation Guide

### 1. Clone Repository

```bash
git clone https://github.com/Rifan214/ScreenMirror.git
cd ScreenMirror
```

### 2. Create Virtual Environment

On Windows, create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

If activation is blocked in PowerShell, run:

```bash
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Android Platform Tools

Android Platform Tools are the official Google utilities that provide `adb` and related device-management tools. ScreenMirror uses `adb.exe` to detect and communicate with Android devices.

Download Android Platform Tools from the official Android Developers website:

https://developer.android.com/tools/releases/platform-tools

After downloading and extracting the ZIP file, place the files inside the project like this:

```text
tools/
|-- platform-tools/
|   |-- adb.exe
|   |-- AdbWinApi.dll
|   `-- AdbWinUsbApi.dll
```

You can also add `platform-tools` to your system `PATH`, but keeping it inside the project makes setup easier for contributors.

### 5. Download scrcpy

scrcpy is an open-source tool that mirrors and controls Android devices from a computer. ScreenMirror uses scrcpy for screen mirroring and screen recording.

Download scrcpy from the official GitHub releases page:

https://github.com/Genymobile/scrcpy/releases

After downloading and extracting the archive, place the files inside the project like this:

```text
tools/
`-- scrcpy/
    |-- scrcpy.exe
    `-- required files
```

Keep `scrcpy.exe` and its required DLL files together in the same folder.

### 6. Verify Installation

Run the following commands to confirm the tools are available:

```bash
adb devices
```

Expected result:

- ADB starts successfully
- Your Android device appears in the list after USB debugging is enabled and authorization is accepted

```bash
scrcpy
```

Expected result:

- scrcpy opens a window for a connected Android device
- If no device is available, scrcpy should report that no device is connected or that authorization is required

## Android Setup

### Enable Developer Options

1. Open `Settings` on your Android device.
2. Scroll to `About phone`.
3. Find `Build number`.
4. Tap `Build number` seven times.
5. Enter your device PIN, pattern, or password if prompted.
6. A message should appear confirming that Developer Options are enabled.

### Enable USB Debugging

1. Go back to `Settings`.
2. Open `Developer options`.
3. Find `USB debugging`.
4. Turn it on.
5. Confirm any warning dialogs that appear.

### Connect Device

1. Use a USB cable to connect the Android device to your PC.
2. Make sure the cable supports data transfer, not only charging.
3. Wait a few seconds for Windows and ADB to detect the device.

### Authorize Computer

1. When you connect for the first time, the phone should display an RSA authorization prompt.
2. Tap `Allow` on the phone.
3. If you want to avoid repeated prompts, optionally check the option to always allow this computer.
4. Re-run `adb devices` if needed to confirm the status changes to `device`.

## Running the Application

Start the application with:

```bash
python main.py
```

The main window should open, the application should begin checking for connected devices, and the device list should populate once ADB detects a valid Android device.

## Project Structure

```text
ScreenMirror/
|-- main.py
|-- requirements.txt
|-- core/
|-- ui/
|-- workers/
|-- tools/
|-- screenshots/
|-- recordings/
`-- logs/
```

- `main.py` - Application entry point
- `core/` - ADB, scrcpy, file transfer, wireless, and utility logic
- `ui/` - Qt windows, panels, dialogs, and styling
- `workers/` - Background workers for monitoring and long-running tasks
- `tools/` - Bundled external tools such as ADB and scrcpy
- `screenshots/` - Captured screenshots
- `recordings/` - Screen recording output
- `logs/` - Application logs and diagnostics

## Roadmap

Future goals for the project include:

- Better UI
- Embedded scrcpy window
- Wireless ADB support
- File transfer support
- Multi-device support

## License

ScreenMirror is open source and licensed under the MIT License.

## Disclaimer

- This project is not affiliated with Google.
- Android is a trademark of Google.
- Users are responsible for enabling USB debugging on their own devices.
