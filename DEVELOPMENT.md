# Development and Testing Guide

## Setting Up Development Environment

### Prerequisites
- Python 3.11+
- Git (optional)
- Android device for testing

### Installation for Development

```bash
# Clone or extract the project
cd "path/to/Screen Mirror"

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest pytest-cov pylint black
```

## Running the Application

### Development Mode
```bash
python main.py
```

### Debug Mode
Set environment variable before running:
```bash
# Windows
set DEBUG=1
python main.py

# Linux/macOS
DEBUG=1 python main.py
```

## Testing Workflow

### 1. Device Setup

**First Time:**
```bash
# Enable USB debugging on your Android phone
# Settings → About Phone → Tap Build Number 7 times
# Settings → Developer Options → Enable USB Debugging

# Connect device via USB and authorize

# Verify connection
adb devices
# Should show: DEVICE_ID        device
```

**For Wireless Testing:**
```bash
# After USB connection:
adb tcpip 5555

# Get device IP:
adb shell ip addr show wlan0

# Connect wirelessly:
adb connect DEVICE_IP:5555

# Disconnect USB
```

### 2. Test Scenarios

#### Device Detection
- [ ] Connect device via USB
- [ ] Device appears in list within 3 seconds
- [ ] Device info displays: model, brand, Android version
- [ ] Disconnect device → removes from list
- [ ] Reconnect → reappears

#### Screen Mirroring
- [ ] Select device
- [ ] Click "Start Mirror"
- [ ] scrcpy window opens
- [ ] Screen displays device content
- [ ] Keyboard input works
- [ ] Mouse clicks work
- [ ] Click "Stop Mirror"
- [ ] Window closes gracefully

#### Device Control
- [ ] Home button → goes to home
- [ ] Back button → goes back
- [ ] Recent Apps → shows recents
- [ ] Power button → toggles screen
- [ ] Volume Up/Down → changes volume

#### Screenshot
- [ ] Select device
- [ ] Click "Screenshot"
- [ ] File appears in `screenshots/` folder
- [ ] File is valid PNG
- [ ] Filename includes device ID and timestamp

#### Recording
- [ ] Select device
- [ ] Click "Start Recording"
- [ ] Timer shows and increments
- [ ] Interact with device
- [ ] Click "Stop Recording"
- [ ] File appears in `recordings/` folder
- [ ] File is valid MP4

#### File Transfer
- [ ] Push file: Select file → appears on device
- [ ] Pull file: Select remote path → file downloaded
- [ ] Install APK: Select APK → installed on device

#### Wireless Connection
- [ ] Connect via WiFi
- [ ] Device appears in list
- [ ] Can still mirror/control
- [ ] Can transfer files

### 3. Error Testing

Test these error conditions:

```bash
# Device offline/disconnected
# Expected: Show "Offline" in status, disable controls

# ADB missing
# Expected: Show warning, disable some features

# scrcpy missing
# Expected: Show error when trying to mirror

# USB unplugged during mirror
# Expected: Stop mirror gracefully, show error

# File transfer with invalid path
# Expected: Show error dialog
```

## Code Quality

### Style Guidelines
- Follow PEP 8
- Use type hints
- Add docstrings
- Keep functions small (< 50 lines)
- Use meaningful variable names

### Code Review Checklist
- [ ] All imports used
- [ ] No hardcoded paths (use Path objects)
- [ ] Error handling for all external operations
- [ ] Logging added for important events
- [ ] No blocking operations on main thread
- [ ] Thread-safe operations
- [ ] UI feedback for user actions

### Running Linter
```bash
pylint core/ ui/ workers/ main.py
```

### Code Formatting
```bash
black core/ ui/ workers/ main.py
```

## Performance Testing

### Monitor Resource Usage
```bash
# Watch CPU and memory while mirroring
tasklist | findstr "python"

# Get detailed stats
wmic process where name="python.exe" get name,ProcessId,UserModeTime,KernelModeTime
```

### Test Scenarios
1. **Idle** - App running, no operations
   - Expected CPU: < 2%
   - Expected Memory: 100-150 MB

2. **During Mirroring** - Screen display
   - Expected CPU: 5-15%
   - Expected Memory: 150-250 MB

3. **Recording** - Screen recording active
   - Expected CPU: 10-20%
   - Expected Memory: 200-300 MB

4. **File Transfer** - Large file push/pull
   - Should not block UI
   - Progress should be shown

## Building Distribution

### Create Standalone EXE
```bash
cd build
./build_exe.bat
```

Output: `dist/AndroidUSBScreenViewer.exe`

### Minimal Distribution Package
```bash
dist/
├── AndroidUSBScreenViewer.exe
├── tools/
│   ├── adb.exe
│   ├── AdbWinApi.dll
│   ├── AdbWinUsbApi.dll
│   └── scrcpy.exe
└── README.txt (quick start)
```

## Debugging Tips

### Enable Detailed Logging
Edit `core/logger.py`:
```python
self._logger.setLevel(logging.DEBUG)  # Change from INFO to DEBUG
```

### Add Debug Prints
```python
from core.logger import get_logger
logger = get_logger(__name__)
logger.debug(f'Variable value: {variable}')
```

### Inspect Device Commands
```bash
# Enable ADB logging
adb logcat

# Specific app logs
adb logcat | grep "app_name"

# Clear logs
adb logcat -c
```

### Monitor scrcpy Details
```bash
# Run scrcpy with verbose output
scrcpy --verbose --log-level debug
```

## Common Issues During Development

### PyQt5 Issues
```python
# If imports fail:
pip install --upgrade PyQt5

# If platform specific:
# Windows: pip install PyQt5==5.15.9
# Linux: pip install PyQt5
```

### ADB Issues
```bash
# If adb not recognized:
# 1. Add to PATH
# 2. Or place in tools/ folder
# 3. Or: pip install platformtools

# Connection issues:
adb kill-server
adb devices  # Will restart server
```

### scrcpy Issues
```bash
# If window doesn't appear:
# 1. Ensure device is authorized
# 2. Ensure USB debugging enabled
# 3. Try manual: scrcpy -s DEVICE_ID

# Permission issues:
# Windows: Run as Administrator
# Linux/Mac: sudo scrcpy
```

## Git Workflow

### Branches
- `main` - Stable release
- `develop` - Development branch
- `feature/*` - Feature branches

### Commit Messages
```
[FEATURE] Add wireless connection support
[FIX] Fix screenshot timing issue
[REFACTOR] Improve device manager architecture
[DOCS] Update installation guide
```

## Release Checklist

- [ ] All tests pass
- [ ] No critical bugs in logs
- [ ] Performance acceptable
- [ ] Documentation updated
- [ ] Version bumped in code
- [ ] Build succeeds
- [ ] EXE works standalone
- [ ] README current

## Contributing

1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes
3. Test thoroughly
4. Commit with clear message
5. Submit for review

## Performance Optimization Ideas

1. **Cache device info** - Don't query every 3 seconds
2. **Lazy load** - Load panels only when needed
3. **Connection pooling** - Reuse ADB connections
4. **Async operations** - More threading for I/O
5. **Data compression** - For file transfers

## Future Development

### Planned Features
- [ ] Drag & drop file transfer
- [ ] APK manager (list installed apps)
- [ ] Remote shell interface
- [ ] Device file browser
- [ ] Clipboard sync
- [ ] Touch event visualization

### Known Limitations
- No simultaneous multi-device mirroring
- Audio not captured
- No video codec selection
- No custom key mappings

---

Happy developing! 🚀

Questions? Check the logs in `logs/` folder.
