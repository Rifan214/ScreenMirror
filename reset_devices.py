#!/usr/bin/env python3
"""
Reset device cache and test detection.
Run this to clear old device references and test ADB properly.
"""

import subprocess
import sys
from pathlib import Path

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from core.adb_manager import ADBManager
from core.logger import get_logger

logger = get_logger(__name__)

def reset_adb():
    """Reset ADB daemon."""
    print("\n🔄 Resetting ADB daemon...\n")
    
    adb_mgr = ADBManager()
    if not adb_mgr.is_available():
        print("❌ ADB not found!")
        return False
    
    try:
        # Kill ADB server
        print("  • Killing ADB server...")
        subprocess.run([str(adb_mgr.adb_path), 'kill-server'], 
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL)
        
        # Wait a moment
        import time
        time.sleep(1)
        
        # Restart ADB
        print("  • Starting ADB server...")
        subprocess.run([str(adb_mgr.adb_path), 'start-server'], 
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL)
        
        time.sleep(1)
        
        print("✅ ADB daemon reset successfully!\n")
        return True
    
    except Exception as e:
        print(f"❌ Error resetting ADB: {e}\n")
        return False

def list_devices():
    """List all connected devices."""
    print("🔍 Scanning for connected devices...\n")
    
    adb_mgr = ADBManager()
    if not adb_mgr.is_available():
        print("❌ ADB not found!")
        return
    
    devices = adb_mgr.get_devices()
    
    if not devices:
        print("❌ No devices found!")
        print("\n📱 Checklist:")
        print("  ✓ Phone connected via USB?")
        print("  ✓ USB Debugging enabled?")
        print("  ✓ Authorization dialog tapped 'Allow'?")
        print("\n💡 Try: Disconnect USB, wait 2 seconds, reconnect")
        return
    
    print(f"✅ Found {len(devices)} device(s):\n")
    
    for device_id in devices:
        info = adb_mgr.get_device_info(device_id)
        if info:
            print(f"  📱 {info.model} ({device_id})")
            print(f"     • Brand: {info.brand}")
            print(f"     • Android: {info.android_version}")
            print(f"     • Resolution: {info.resolution[0]}x{info.resolution[1]}")
            print(f"     • Battery: {info.battery}%")
            print()
        else:
            print(f"  📱 Device: {device_id}\n")

def main():
    """Main function."""
    print("\n" + "="*50)
    print("  ANDROID USB SCREEN VIEWER - Device Reset Tool")
    print("="*50)
    
    # Reset ADB
    if not reset_adb():
        sys.exit(1)
    
    # List devices
    list_devices()
    
    print("="*50)
    print("\n✅ Done! Now run: python main.py\n")

if __name__ == '__main__':
    main()
