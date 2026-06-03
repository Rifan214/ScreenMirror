# 📱 Setup USB Debugging - Complete Guide

## ⚠️ Status: No Devices Detected

Tidak ada Android device yang terdeteksi di komputer Anda.

---

## ✅ Solusi: Enable USB Debugging

### Step-by-Step untuk Enable USB Debugging

#### Langkah 1: Buka Settings di Phone
```
Settings (Pengaturan)
```

#### Langkah 2: Cari "About Phone" / "Tentang Ponsel"
```
Settings
  └─ About Phone  (atau "Tentang Ponsel")
```

#### Langkah 3: Tap "Build Number" 7 Kali
```
Cari field "Build Number"
Ketuk berulang-ulang 7 KALI
Nunggu sampai muncul pesan "Developer Mode Enabled"
```

#### Langkah 4: Kembali ke Settings
```
Settings
```

#### Langkah 5: Buka "Developer Options" / "Opsi Pengembang"
```
Sekarang harus ada menu baru:
Settings
  ├─ System
  ├─ About Phone
  └─ Developer Options  ← NEW!
```

#### Langkah 6: Enable "USB Debugging"
```
Developer Options
  └─ USB Debugging  ← TOGGLE ON (Aktifkan)
```

#### Langkah 7: Confirm dengan OK
```
Akan muncul warning, tap "OK" untuk confirm
```

---

## 🔌 Sambungkan via USB

### Cara Sambung:
1. Ambil **USB cable** (charger yang ada data line-nya)
2. Colok ke **phone** (port charging)
3. Colok ke **komputer Windows** (USB port)

### Di Phone:
Akan muncul dialog:
```
"Allow USB Debugging?"
```

**TAP "ALLOW" untuk authorize komputer!**

---

## ✔️ Verify Connection

### Test di Terminal:

```powershell
cd "e:\CODING PYTHON\Screen Mirror\tools"
.\adb.exe devices
```

**Harus show:**
```
List of attached devices attached devices
fb4262f2       device
```

If you see `device` status = **Connected!** ✅

---

## 🎯 Troubleshooting

### Problem 1: "adb: command not found"
**Solution:**
- Use full path: `.\adb.exe devices` (with ./)
- Or check tools/ folder exists

### Problem 2: Device shows "offline"
**Solution:**
- Unplug USB
- Wait 5 seconds
- Plug back
- Tap "Allow" again

### Problem 3: Dialog "Allow USB Debugging" tidak muncul
**Solution:**
- USB Debugging harus ON di Settings
- Try different USB cable (ada data line)
- Try different USB port on computer

### Problem 4: Still not detected?
**Solution:**
```powershell
# Kill and restart ADB:
.\adb.exe kill-server
.\adb.exe start-server
.\adb.exe devices
```

---

## 📋 Checklist Sebelum Run App

- [ ] Phone physically connected via USB cable
- [ ] Build Number tapped 7 times (Developer Options visible)
- [ ] USB Debugging turned ON
- [ ] "Allow USB Debugging?" dialog tapped "ALLOW"
- [ ] `adb devices` shows device with "device" status
- [ ] ADB reset successfully

---

## 🚀 Setelah Semua Setup

### 1. Run Reset Script:
```powershell
python reset_devices.py
```

Should show: `✅ Found X device(s)`

### 2. Run App:
```powershell
python main.py
```

### 3. Device Muncul di App:
```
Left panel → Connected Devices
Device name (model)
```

### 4. Click Start Mirror:
```
Jendela scrcpy terbuka
Menampilkan layar Android
```

---

## 💡 Pro Tips

**Tip 1:** Use original USB cable if possible
**Tip 2:** Some phones need different USB mode setting
**Tip 3:** Try different USB port on computer
**Tip 4:** Some antivirus software can block USB - disable temporarily

---

## 🔗 Official Guides

- Android: https://developer.android.com/studio/debug/dev-options
- ADB: https://developer.android.com/tools/adb
- scrcpy: https://github.com/Genymobile/scrcpy

---

## ✨ Next Action

1. **Follow steps above** to enable USB Debugging
2. **Connect phone** via USB
3. **Tap "ALLOW"** on dialog
4. **Run:** `python reset_devices.py`
5. **Verify:** Should show device
6. **Run:** `python main.py`
7. **Enjoy!** 🎉

---

**Still having issues?**

Check these files for more help:
- `QUICK_GUIDE.md` - Usage guide
- `README.md` - Full documentation
- `SETUP_ADB_SCRCPY.md` - Tool installation

---

**Next Step: Enable USB Debugging on your phone now!** 📱
