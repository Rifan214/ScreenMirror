# Android USB Screen Viewer - QUICKSTART GUIDE

Get up and running in 5 minutes!

## Prerequisites

- Windows 10/11
- Python 3.11+
- Android device with USB Debugging enabled
- USB cable

## 5-Minute Setup

### Step 1: Install Python Dependencies (1 min)

```bash
pip install -r requirements.txt
```

### Step 2: Get ADB (2 min)

**Option A - Fastest (Windows):**
```bash
choco install adb
```

**Option B - Manual Download:**
1. Download: https://developer.android.com/studio/releases/platform-tools
2. Extract the ZIP file
3. Copy all files to `tools/` folder in this project
4. Or add the extracted folder to your Windows PATH

**Option C - Verify Installation:**
```bash
adb version
```
Should show version number

### Step 3: Get scrcpy (1 min)

**Option A - Using Chocolatey (Fastest):**
```bash
choco install scrcpy
```

**Option B - Manual Download:**
1. Download: https://github.com/Genymobile/scrcpy/releases
2. Get latest `scrcpy-win64-vX.X.zip`
3. Extract `scrcpy.exe` to `tools/` folder in this project
4. Or add the extracted folder to your Windows PATH

**Option C - Verify Installation:**
```bash
scrcpy --version
```
Should show version number

### Step 4: Enable USB Debugging on Phone (1 min)

1. Open Settings → About Phone
2. Tap "Build Number" 7 times
3. Go to Settings → Developer Options
4. Enable "USB Debugging"
5. Plug in phone via USB
6. Tap "Allow" on authorization dialog

### Step 5: Run the App (Instant!)

```bash
python main.py
```

**That's it!** 🎉

## First Test

1. App starts → Device appears in list
2. Click device to select
3. Click "Start Mirror"
4. scrcpy window opens
5. You're controlling your phone from Windows!

## Quick Commands

| Action | How |
|--------|-----|
| Take Screenshot | Click "Screenshot" button |
| Record Screen | Click "Start Recording" → Stop when done |
| Send Home Key | Click "Home" button |
| Send Back | Click "Back" button |
| Control Volume | Click "Volume Up/Down" |
| Power Off | Click "Power" button |

## Troubleshooting (30 seconds)

**"Device not found"**
- ✓ Enable USB Debugging: Settings → Developer Options
- ✓ Tap "Allow" on phone's authorization prompt
- ✓ Try: `adb kill-server` in terminal

**"ADB not found"**
- ✓ Install Chocolatey: https://chocolatey.org/install
- ✓ Then: `choco install adb`
- ✓ Or copy adb.exe to `tools/` folder
- ✓ Or add adb folder to Windows PATH

**"scrcpy not found"**
- ✓ Extract scrcpy.exe to `tools/` folder
- ✓ Or: `choco install scrcpy` (if using Chocolatey)

**"Mirroring doesn't start"**
- ✓ Close scrcpy if already open
- ✓ Disconnect/reconnect USB
- ✓ Restart app

## File Locations

| What | Where |
|------|-------|
| Screenshots | `screenshots/` |
| Recordings | `recordings/` |
| Logs | `logs/` |
| Settings | `.android_usb_viewer/` |

## Keyboard Shortcuts (in scrcpy window)

- `Right-click` → Menu options
- `Scroll` → Zoom in/out
- `Ctrl+C` → Close mirror

## Next Steps

1. ✅ Explore the Control Panel buttons
2. ✅ Try recording a short video
3. ✅ Install an APK using "Device Menu" → "Install APK"
4. ✅ Try wireless connection (Settings → General)

## Full Documentation

See `README.md` for complete guide and advanced features.

## Pro Tips

💡 **Low FPS at 1280px?** → Reduce max size to 720px in Settings
💡 **Laggy screen?** → Lower bitrate in Settings
💡 **Quick record?** → Click "Start Recording", interact, click stop
💡 **No USB?** → Use wireless after first USB connection

## Support

Check `logs/` folder for detailed error messages.

## Ready?

```bash
python main.py
```

Enjoy! 🚀
