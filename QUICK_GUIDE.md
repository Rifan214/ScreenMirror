# ✅ Android USB Screen Viewer - Quick Start

## 🎯 5-Step Setup

### Step 1: Install Dependencies ✅ (Already Done)
```powershell
pip install -r requirements.txt
```

### Step 2: Get ADB ✅ (Already Done)
Check if ADB is in `tools/` folder:
```powershell
ls tools/adb.exe
```

If not found, download from: https://developer.android.com/studio/releases/platform-tools

### Step 3: Get scrcpy ✅ (Already Done)
Check if scrcpy is in `tools/` folder:
```powershell
ls tools/scrcpy.exe
```

If not found, download from: https://github.com/Genymobile/scrcpy/releases

### Step 4: Setup Android Phone
1. **Connect phone via USB cable**
2. **Enable USB Debugging:**
   - Settings → About Phone → Tap "Build Number" 7 times
   - Settings → Developer Options → Enable "USB Debugging"
3. **Tap "Allow" on authorization dialog**

### Step 5: Run the App
```powershell
python main.py
```

---

## 🚨 Troubleshooting

### Problem 1: App window won't open
**Solution:**
```powershell
# Stop: Ctrl+C in terminal
# Try again with verbose output:
python -u main.py
```

### Problem 2: "Device not found"
**Meaning:** No Android device connected via USB

**Solution:**
1. Check USB cable is connected
2. Check phone has USB Debugging enabled
3. Check USB authorization dialog on phone (tap "Allow")
4. Try: `adb devices` in terminal to verify connection

### Problem 3: "Scrcpy failed: unknown option"
**Meaning:** Installed scrcpy version doesn't support some options

**Solution:**
- Download latest scrcpy from: https://github.com/Genymobile/scrcpy/releases
- Extract ALL files to `tools/` folder (not just scrcpy.exe)
- Restart app

### Problem 4: "QObject::setParent: Cannot set parent, new parent is in a different thread"
**Meaning:** Threading issue (usually doesn't stop the app)

**Solution:**
- App should still work despite this warning
- Try connecting device and clicking buttons
- Check if mirroring starts

---

## 🎮 Using the App

### Step 1: Run App
```powershell
python main.py
```

### Step 2: Connect Android Phone
- Plug in via USB
- Enable USB Debugging on phone
- Allow USB authorization

### Step 3: App shows device in list
- Device appears on the LEFT panel
- Shows: Model, Brand, Android Version, Battery

### Step 4: Select Device
- Click device name in left panel

### Step 5: Start Mirror
- Click the **"Start Mirror"** button (green)
- scrcpy window opens showing phone screen

### Step 6: Control Your Phone
- **Keyboard & Mouse:** Works in scrcpy window
- **Buttons in app:**
  - Home, Back, Power
  - Volume Up/Down
  - Rotate, Lock Screen

### Step 7: Take Screenshot
- Click **"Screenshot"** button
- Saved to `screenshots/` folder

### Step 8: Record Video
- Click **"Start Recording"** button
- Phone screen is recorded
- Click **"Stop Recording"** button
- Saved to `recordings/` folder as MP4

---

## 📋 Minimum Requirements

- ✅ Windows 10/11
- ✅ Python 3.11+
- ✅ Android 5.0+ device
- ✅ USB cable
- ✅ ADB (Android SDK Platform Tools)
- ✅ scrcpy

---

## 🔍 Verify Everything Works

### Test ADB
```powershell
cd tools
.\adb.exe devices
```

Should list connected devices

### Test scrcpy
```powershell
cd tools
.\scrcpy.exe --version
```

Should show version number

### Run App
```powershell
cd ..
python main.py
```

Should open GUI window

---

## 📂 File Structure

```
e:\CODING PYTHON\Screen Mirror\
├── main.py                    ← RUN THIS
├── requirements.txt           ← pip install -r this
├── tools/
│   ├── adb.exe              ← Android SDK
│   ├── scrcpy.exe           ← Screen mirror
│   └── (other files)
├── core/                      ← Core modules
├── ui/                        ← UI components
├── workers/                   ← Background threads
├── screenshots/               ← Your screenshots
├── recordings/                ← Your videos
└── logs/                      ← Error logs
```

---

## 🆘 Still Having Issues?

1. **Check logs:** `logs/` folder
2. **Read README.md:** Full documentation
3. **Check internet:** For debugging info
4. **Restart computer:** Sometimes fixes USB issues

---

## ✨ Advanced Features

### Wireless Connection
1. First connect via USB (required once)
2. Toolbar → Enter IP address → Click "Connect"
3. Future connections can be wireless

### File Transfer
- Device Menu → Push File / Pull File
- Async operations (UI won't freeze)

### Settings
- Tools Menu → Settings
- Configure resolution, bitrate, refresh interval

### Multi-Device
- Select different device from left panel
- Each device can be mirrored separately

---

## 🎉 You're Ready!

**Next Step:** Connect Android phone and start mirroring! 📱

```powershell
python main.py
```

Enjoy! 🚀
