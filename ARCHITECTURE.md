# Project Structure Overview

## Application Architecture

```
Android USB Screen Viewer
├── Entry Point
│   └── main.py .......................... Application launcher
│
├── Core Modules (core/)
│   ├── adb_manager.py .................. ADB communication & device control
│   ├── scrcpy_manager.py ............... Screen mirroring engine
│   ├── device_manager.py ............... Device detection & monitoring
│   ├── wireless_manager.py ............. WiFi ADB connections
│   ├── file_transfer.py ................ Push/pull files & APK install
│   ├── logger.py ....................... Centralized logging
│   └── utils.py ........................ Helper functions
│
├── UI Components (ui/)
│   ├── main_window.py .................. Main application window
│   ├── device_panel.py ................. Connected devices list
│   ├── mirror_panel.py ................. Screen mirror display
│   ├── control_panel.py ................ Device control buttons
│   ├── log_panel.py .................... Real-time logs console
│   ├── toolbar.py ...................... Quick access toolbar
│   ├── settings_dialog.py .............. Settings configuration
│   └── styles.py ....................... Dark theme styling
│
├── Background Workers (workers/)
│   └── adb_worker.py ................... QThread worker classes
│
├── Documentation
│   ├── README.md ....................... Complete user guide
│   ├── QUICKSTART.md ................... 5-minute setup guide
│   └── ARCHITECTURE.md ................. This file
│
├── Configuration
│   ├── requirements.txt ................ Python dependencies
│   ├── .gitignore ...................... Git ignore rules
│   ├── LICENSE ......................... MIT License
│   └── build/
│       ├── build_exe.bat ............... Batch build script
│       └── android_usb_screen_viewer.spec ... PyInstaller config
│
├── Runtime Directories
│   ├── screenshots/ .................... Screenshot storage
│   ├── recordings/ ..................... Recording storage
│   ├── logs/ ........................... Application logs
│   └── tools/ .......................... ADB & scrcpy binaries
│
└── Assets (assets/)
    ├── icons/ .......................... Application icons
    └── themes/ ......................... Theme resources
```

## Module Dependencies

```
main.py
    ↓
ui/main_window.py
    ├── core/adb_manager.py
    ├── core/device_manager.py
    ├── core/scrcpy_manager.py
    ├── core/wireless_manager.py
    ├── core/file_transfer.py
    ├── workers/adb_worker.py (QThread)
    └── ui/[panels, dialogs].py
        └── core/[managers].py
```

## Data Flow

### Device Detection Flow
```
Device Monitor Worker (QThread)
    ↓
ADB Manager (adb devices)
    ↓
Device Manager (stores & tracks)
    ↓
UI: Device Panel (displays list)
```

### Screen Mirroring Flow
```
User clicks "Start Mirror"
    ↓
Scrcpy Manager (subprocess.Popen)
    ↓
scrcpy.exe (opens window)
    ↓
Screen displayed / User controls → ADB injection
```

### Screenshot Flow
```
User clicks "Screenshot"
    ↓
Screenshot Worker (QThread)
    ↓
ADB Manager (screencap command)
    ↓
File saved to screenshots/
    ↓
UI notification
```

## Key Features Implementation

### 1. USB Device Detection
- **File**: `core/adb_manager.py`
- **Method**: `ADBManager.get_devices()`
- **Frequency**: Every 3 seconds (configurable)
- **Data**: Device ID, model, brand, Android version, battery, resolution

### 2. Screen Mirroring
- **File**: `core/scrcpy_manager.py`
- **Tool**: scrcpy.exe (subprocess)
- **Features**: Mouse/keyboard control, resizable, configurable quality
- **Non-blocking**: Runs in subprocess with monitoring thread

### 3. Device Control
- **File**: `core/adb_manager.py`
- **Method**: `ADBManager.input_keyevent()`
- **Keys**: Home (3), Back (4), Recent (187), Power (26), Volume (24/25)

### 4. Screenshot Capture
- **File**: `core/adb_manager.py`
- **Method**: `ADBManager.take_screenshot()`
- **Command**: `adb exec-out screencap -p`
- **Format**: PNG with automatic timestamp

### 5. Screen Recording
- **File**: `core/scrcpy_manager.py`
- **Method**: `ScrcpyManager.start_recording()`
- **Option**: `scrcpy --record output.mp4`
- **Format**: MP4 video with configurable bitrate

### 6. File Transfer
- **File**: `core/file_transfer.py`
- **Commands**: 
  - `adb push` (computer → device)
  - `adb pull` (device → computer)
  - `adb install` (APK installation)
- **Non-blocking**: Async threads for UI responsiveness

### 7. Wireless ADB
- **File**: `core/wireless_manager.py`
- **Setup**: `adb tcpip 5555` + `adb connect IP:5555`
- **Storage**: Saved connections in `~/.android_usb_viewer/`

### 8. UI & Styling
- **File**: `ui/styles.py`
- **Theme**: Dark mode with custom colors
- **Framework**: PyQt5 with signals/slots

## Threading Model

### Main Thread
- Qt event loop
- UI updates
- Signal/slot connections

### Worker Threads
- Device monitoring (DeviceMonitorWorker)
- Screenshot capture (ScreenshotWorker)
- Screen recording (RecordingWorker)
- ADB commands (ADBCommandWorker)

All workers report results via Qt signals to avoid UI blocking.

## Signal/Slot Architecture

```
Device Monitor Worker
    ├── device_connected(str) → on_device_connected()
    ├── device_disconnected(str) → on_device_disconnected()
    └── devices_list_changed(list) → refresh_panel()

Screenshot Worker
    ├── screenshot_ready(Path) → on_screenshot_ready()
    └── screenshot_error(str) → on_screenshot_error()

Recording Worker
    ├── recording_started() → update_ui()
    ├── recording_time(str) → update_timer()
    └── recording_error(str) → on_recording_error()

Mirror Panel
    ├── mirroring_started() → start_mirroring()
    └── mirroring_stopped() → stop_mirroring()

Control Panel
    ├── home_pressed() → send_home()
    ├── back_pressed() → send_back()
    └── ... (8 control signals)
```

## Error Handling

### Graceful Degradation
- ADB not available → Show warning, limit features
- scrcpy not available → Disable mirroring
- Device disconnected → Cleanup, notify user
- Process crash → Log, show error dialog

### User Feedback
- Status bar messages
- Error dialogs (QMessageBox)
- Console logs (color-coded)
- Detailed logging to file

## Performance Considerations

### Optimization Strategies
1. **Subprocess Monitoring**: Non-blocking, uses threads
2. **UI Updates**: Signals/slots prevent freezing
3. **Device Polling**: 3-second interval (configurable)
4. **Log Size**: Capped at 1000 messages in memory
5. **Process Management**: Graceful shutdown, resource cleanup

### Resource Usage
- Memory: ~100-200 MB (idle), depends on mirroring quality
- CPU: Low when idle, varies with mirroring bitrate/FPS
- Disk: Only for logs and recordings

## Security Measures

1. **Command Sanitization**: Shell metacharacters escaped
2. **File Paths**: Validated and sanitized
3. **IP Validation**: Regular expression validation
4. **Subprocess Safety**: List-based arguments (no shell=True)
5. **Timeout Handling**: Commands timeout to prevent hangs

## Testing Checklist

- [ ] Device detection works
- [ ] Start/stop mirroring
- [ ] Take screenshot
- [ ] Start/stop recording
- [ ] All control buttons work
- [ ] File transfer operations
- [ ] Wireless connection
- [ ] Settings persist
- [ ] Error handling works
- [ ] UI responsive during operations

## Future Enhancement Possibilities

1. **Drag & Drop**: File transfer via drag & drop
2. **Scripting**: Record and replay user actions
3. **Multiple Devices**: Simultaneous mirroring
4. **Audio Capture**: Record device audio (requires additional setup)
5. **Remote Control**: Control from other devices
6. **Plugin System**: Custom extensions
7. **Optimizations**: Hardware acceleration, codec selection

## Build & Deployment

### Development
```bash
pip install -r requirements.txt
python main.py
```

### Production (Standalone EXE)
```bash
cd build
python build_exe.bat
```

Outputs: `dist/AndroidUSBScreenViewer.exe` (requires tools folder with adb/scrcpy)

## Troubleshooting Tips

1. **Check logs**: Look in `logs/` for detailed error messages
2. **Verify tools**: Menu → Tools → Check ADB/scrcpy
3. **Test ADB**: Run `adb devices` in terminal
4. **Update drivers**: USB device drivers might be outdated
5. **Restart app**: Often solves connection issues

---

**Architecture designed for:**
✓ Maintainability - Modular, clear separation of concerns
✓ Extensibility - Easy to add new features
✓ Reliability - Error handling, logging, recovery
✓ Performance - Threading, non-blocking operations
✓ User Experience - Responsive UI, clear feedback
