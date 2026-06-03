# Setup ADB and scrcpy - Windows

## Quick Setup (Choose ONE Method)

### Method 1: Using Chocolatey (Easiest - 2 minutes)

If you have Chocolatey installed:

```powershell
choco install adb
choco install scrcpy
```

**Don't have Chocolatey?** Install it first: https://chocolatey.org/install

---

### Method 2: Manual Download (Most Reliable - 5 minutes)

#### Step 1: Get ADB

1. Go to: https://developer.android.com/studio/releases/platform-tools
2. Click download link for **Windows** → `platform-tools-latest-windows.zip`
3. Extract the ZIP file
4. Inside you'll see: `adb.exe`, `AdbWinApi.dll`, `AdbWinUsbApi.dll`, etc.
5. Copy ALL files from the extracted folder to: `tools/` (create folder if needed)

#### Step 2: Get scrcpy

1. Go to: https://github.com/Genymobile/scrcpy/releases
2. Find latest release (e.g., v2.4)
3. Download: `scrcpy-win64-v2.4.zip` (the one with -win64)
4. Extract the ZIP file
5. Find `scrcpy.exe`
6. Copy it to: `tools/` folder (same as ADB files)

---

### Method 3: Add to Windows PATH (Advanced)

If you already have ADB and scrcpy installed elsewhere:

**Windows 10/11:**
1. Open: Settings → System → About → Advanced System Settings
2. Click: "Environment Variables"
3. Under "User variables", click "Path" → Edit
4. Add new line: path to your ADB folder
5. Add new line: path to your scrcpy folder
6. Click OK

Then the app will auto-find them!

---

## Verify Installation

```powershell
# Test ADB
adb version

# Test scrcpy
scrcpy --version
```

Both should show version numbers.

---

## If tools/ Method

Create this folder structure:
```
e:\CODING PYTHON\Screen Mirror\
├── tools/
│   ├── adb.exe
│   ├── AdbWinApi.dll
│   ├── AdbWinUsbApi.dll
│   ├── scrcpy.exe
│   └── (other files)
└── main.py
```

The app will automatically find them!

---

## What Next?

Once you have ADB and scrcpy installed:

```powershell
cd "e:\CODING PYTHON\Screen Mirror"
python main.py
```

Your app will work! 🎉

---

## Troubleshooting

**"Still not found?"**
1. Check `tools/` folder exists
2. Check files are actually there: `dir tools/`
3. Try restarting the app
4. Check logs/ folder for error details

**"Need more help?"**
- ADB docs: https://developer.android.com/tools/adb
- scrcpy docs: https://github.com/Genymobile/scrcpy

---

**Recommended: Use Chocolatey (Method 1) - Fastest & Easiest!**
