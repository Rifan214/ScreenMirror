# 🔧 Fix: scrcpy Error

## Problem
`scrcpy.exe` membutuhkan library tambahan (SDL2, FFmpeg, dll) yang tidak tersedia di folder tools/.

## Solution: Download scrcpy LENGKAP (dengan semua dependencies)

### Step 1: Download Versi Lengkap
1. Go to: https://github.com/Genymobile/scrcpy/releases/latest
2. Find: **scrcpy-win64-vX.X.zip** (latest version, e.g., v2.4)
3. **IMPORTANT:** Download file yang **BESAR** (lebih dari 50 MB) - ini versi lengkap!

### Step 2: Replace Files
1. Extract the ZIP file
2. Inside you'll see many DLLs (FFmpeg, SDL2, etc.)
3. Copy ALL files from the extracted folder to: `tools/`
4. **This will overwrite the old scrcpy.exe** - that's OK!

### Step 3: Verify
Run this in PowerShell:
```powershell
cd "e:\CODING PYTHON\Screen Mirror\tools"
.\scrcpy.exe --version
```

Should show: `scrcpy X.X` (version number)

### Step 4: Restart App
```powershell
cd "e:\CODING PYTHON\Screen Mirror"
python main.py
```

---

## What You Need to Download

Go to: https://github.com/Genymobile/scrcpy/releases

Look for:
- **scrcpy-win64-v2.4.zip** (or latest version)
- File size should be **50-100 MB** (not a small file!)
- This includes FFmpeg, SDL2, and all dependencies

---

## Quick Link
https://github.com/Genymobile/scrcpy/releases/download/v2.4/scrcpy-win64-v2.4.zip

(Replace v2.4 with latest version if available)

---

## After Installation

Your `tools/` folder should have:
```
tools/
├── scrcpy.exe          ← Main executable
├── ffmpeg.exe          ← Video encoder (IMPORTANT!)
├── ffprobe.exe         ← (sometimes included)
├── SDL2.dll            ← Display library (IMPORTANT!)
├── adb.exe
├── AdbWinApi.dll
├── AdbWinUsbApi.dll
└── (many other DLLs)
```

If you see `SDL2.dll` and `ffmpeg.exe`, you're good!

---

## Then Run App
```powershell
python main.py
```

It should work now! 🎉

---

## Still Having Issues?

### Option 1: Use Alternative - Install via Chocolatey
If you have admin access and Chocolatey installed:
```powershell
choco install scrcpy
```

### Option 2: Use WSL (Windows Subsystem for Linux)
Advanced option - install scrcpy via Linux

### Option 3: Manual Build
Build scrcpy from source - but this is complex

---

**Recommended: Download full scrcpy-win64-vX.X.zip from GitHub (Method 1)**
