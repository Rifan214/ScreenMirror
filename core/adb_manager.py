"""
ADB Manager for Android USB Screen Viewer.
Handles all ADB operations and device communication.
"""

import subprocess
from pathlib import Path
from typing import Optional, List, Dict, Tuple
from dataclasses import dataclass
import json
import re

from .logger import get_logger
from .utils import find_adb, run_command, sanitize_filename

logger = get_logger(__name__)


@dataclass
class DeviceInfo:
    """Data class for device information."""
    device_id: str
    model: str = ''
    brand: str = ''
    android_version: str = ''
    battery: int = 0
    charging: bool = False
    screen_on: bool = False
    resolution: Tuple[int, int] = (0, 0)


class ADBManager:
    """Manages ADB operations and device communication."""
    
    def __init__(self):
        """Initialize ADB Manager."""
        self.adb_path = find_adb()
        if not self.adb_path:
            logger.warning('ADB executable not found. Some features may not work.')
        else:
            logger.info(f'Found ADB at: {self.adb_path}')
    
    def is_available(self) -> bool:
        """Check if ADB is available."""
        return self.adb_path is not None and self.adb_path.exists()
    
    def get_version(self) -> str:
        """
        Get ADB version.
        
        Returns:
            Version string or error message
        """
        if not self.is_available():
            return 'ADB not found'
        
        exit_code, stdout, stderr = run_command([str(self.adb_path), 'version'])
        if exit_code == 0:
            lines = stdout.strip().split('\n')
            return lines[0] if lines else 'Unknown'
        return f'Error: {stderr}'
    
    def get_devices(self) -> List[str]:
        """
        Get list of connected device IDs.
        
        Returns:
            List of device IDs
        """
        if not self.is_available():
            return []
        
        exit_code, stdout, stderr = run_command([str(self.adb_path), 'devices'])
        if exit_code != 0:
            logger.error(f'Failed to get devices: {stderr}')
            return []
        
        devices = []
        lines = stdout.strip().split('\n')
        for line in lines:
            if line.strip() and not line.startswith('List of attached devices'):
                parts = line.split('\t')
                if len(parts) >= 2:
                    device_id = parts[0].strip()
                    status = parts[1].strip()
                    if device_id and device_id != '*' and status == 'device':
                        devices.append(device_id)
        
        return devices
    
    def get_device_info(self, device_id: str) -> Optional[DeviceInfo]:
        """
        Get detailed device information.
        
        Args:
            device_id: Device ID
            
        Returns:
            DeviceInfo object or None
        """
        if not self.is_available():
            return None
        
        try:
            info = DeviceInfo(device_id=device_id)
            
            # Get model
            model = self._shell_cmd(device_id, 'getprop ro.product.model')
            info.model = model.strip() if model else 'Unknown'
            
            # Get brand
            brand = self._shell_cmd(device_id, 'getprop ro.product.brand')
            info.brand = brand.strip() if brand else 'Unknown'
            
            # Get Android version
            version = self._shell_cmd(device_id, 'getprop ro.build.version.release')
            info.android_version = version.strip() if version else 'Unknown'
            
            # Get battery info
            battery_info = self._get_battery_info(device_id)
            if battery_info:
                info.battery = battery_info.get('level', 0)
                info.charging = battery_info.get('charging', False)
            
            # Get screen state
            screen_on = self._shell_cmd(device_id, 'dumpsys power | grep "mScreenOn"')
            info.screen_on = 'true' in screen_on.lower() if screen_on else False
            
            # Get resolution
            resolution = self._get_screen_resolution(device_id)
            info.resolution = resolution
            
            return info
        except Exception as e:
            logger.error(f'Error getting device info for {device_id}: {e}')
            return None
    
    def _shell_cmd(self, device_id: str, command: str) -> str:
        """
        Execute shell command on device.
        
        Args:
            device_id: Device ID
            command: Shell command
            
        Returns:
            Command output
        """
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'shell', command],
            timeout=5
        )
        
        if exit_code == 0:
            return stdout
        return ''
    
    def _get_battery_info(self, device_id: str) -> Optional[Dict]:
        """
        Get battery information.
        
        Args:
            device_id: Device ID
            
        Returns:
            Dictionary with battery info or None
        """
        output = self._shell_cmd(device_id, 'dumpsys battery')
        if not output:
            return None
        
        info = {}
        for line in output.split('\n'):
            if 'level' in line.lower():
                match = re.search(r':\s*(\d+)', line)
                if match:
                    info['level'] = int(match.group(1))
            elif 'status' in line.lower() and 'charging' in line.lower():
                info['charging'] = '2' in line or 'Charging' in line
        
        return info if info else None
    
    def _get_screen_resolution(self, device_id: str) -> Tuple[int, int]:
        """
        Get screen resolution.
        
        Args:
            device_id: Device ID
            
        Returns:
            Tuple of (width, height)
        """
        output = self._shell_cmd(device_id, 'wm size')
        if not output:
            return (0, 0)
        
        match = re.search(r'(\d+)x(\d+)', output)
        if match:
            return (int(match.group(1)), int(match.group(2)))
        
        return (0, 0)
    
    def input_keyevent(self, device_id: str, keycode: int) -> bool:
        """
        Send key event to device.
        
        Args:
            device_id: Device ID
            keycode: Key code number
            
        Returns:
            True if successful
        """
        exit_code, _, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'shell', 'input', 'keyevent', str(keycode)],
            timeout=5
        )
        
        if exit_code != 0:
            logger.error(f'Failed to send keyevent {keycode}: {stderr}')
            return False
        return True
    
    def input_text(self, device_id: str, text: str) -> bool:
        """
        Send text input to device.
        
        Args:
            device_id: Device ID
            text: Text to input
            
        Returns:
            True if successful
        """
        # Sanitize text for shell
        text = text.replace('"', '\\"').replace('$', '\\$')
        
        exit_code, _, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'shell', 'input', 'text', text],
            timeout=5
        )
        
        if exit_code != 0:
            logger.error(f'Failed to input text: {stderr}')
            return False
        return True
    
    def take_screenshot(self, device_id: str, output_path: Path) -> bool:
        """
        Take screenshot from device.
        
        Args:
            device_id: Device ID
            output_path: Path to save screenshot
            
        Returns:
            True if successful
        """
        try:
            exit_code, stdout, stderr = run_command(
                [str(self.adb_path), '-s', device_id, 'exec-out', 'screencap', '-p'],
                timeout=10
            )
            
            if exit_code != 0:
                logger.error(f'Failed to take screenshot: {stderr}')
                return False
            
            # Convert from PNG stream to file
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Use binary mode for screenshot
            process = subprocess.Popen(
                [str(self.adb_path), '-s', device_id, 'exec-out', 'screencap', '-p'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            stdout_data, stderr_data = process.communicate(timeout=10)
            
            if process.returncode == 0:
                with open(output_path, 'wb') as f:
                    f.write(stdout_data)
                logger.info(f'Screenshot saved: {output_path}')
                return True
            
            logger.error(f'Failed to take screenshot: {stderr_data.decode()}')
            return False
        except Exception as e:
            logger.error(f'Error taking screenshot: {e}')
            return False
    
    def push_file(self, device_id: str, local_path: Path, remote_path: str) -> bool:
        """
        Push file to device.
        
        Args:
            device_id: Device ID
            local_path: Local file path
            remote_path: Remote file path
            
        Returns:
            True if successful
        """
        if not local_path.exists():
            logger.error(f'File not found: {local_path}')
            return False
        
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'push', str(local_path), remote_path],
            timeout=30
        )
        
        if exit_code != 0:
            logger.error(f'Failed to push file: {stderr}')
            return False
        
        logger.info(f'File pushed: {local_path} -> {remote_path}')
        return True
    
    def pull_file(self, device_id: str, remote_path: str, local_path: Path) -> bool:
        """
        Pull file from device.
        
        Args:
            device_id: Device ID
            remote_path: Remote file path
            local_path: Local file path
            
        Returns:
            True if successful
        """
        local_path.parent.mkdir(parents=True, exist_ok=True)
        
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'pull', remote_path, str(local_path)],
            timeout=30
        )
        
        if exit_code != 0:
            logger.error(f'Failed to pull file: {stderr}')
            return False
        
        logger.info(f'File pulled: {remote_path} -> {local_path}')
        return True
    
    def install_apk(self, device_id: str, apk_path: Path) -> bool:
        """
        Install APK on device.
        
        Args:
            device_id: Device ID
            apk_path: Path to APK file
            
        Returns:
            True if successful
        """
        if not apk_path.exists():
            logger.error(f'APK file not found: {apk_path}')
            return False
        
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'install', str(apk_path)],
            timeout=60
        )
        
        if exit_code != 0:
            logger.error(f'Failed to install APK: {stderr}')
            return False
        
        logger.info(f'APK installed: {apk_path}')
        return True
    
    def connect_wireless(self, ip_address: str, port: int = 5555) -> bool:
        """
        Connect to device via WiFi/wireless.
        
        Args:
            ip_address: Device IP address
            port: ADB port (default 5555)
            
        Returns:
            True if successful
        """
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), 'connect', f'{ip_address}:{port}'],
            timeout=10
        )
        
        if exit_code != 0 or 'failed' in stdout.lower() or 'failed' in stderr.lower():
            logger.error(f'Failed to connect wirelessly: {stderr or stdout}')
            return False
        
        logger.info(f'Connected wirelessly: {ip_address}:{port}')
        return True
    
    def disconnect_wireless(self, ip_address: str, port: int = 5555) -> bool:
        """
        Disconnect from wireless device.
        
        Args:
            ip_address: Device IP address
            port: ADB port (default 5555)
            
        Returns:
            True if successful
        """
        exit_code, _, stderr = run_command(
            [str(self.adb_path), 'disconnect', f'{ip_address}:{port}'],
            timeout=10
        )
        
        if exit_code != 0:
            logger.error(f'Failed to disconnect: {stderr}')
            return False
        
        logger.info(f'Disconnected: {ip_address}:{port}')
        return True
    
    def enable_tcpip(self, device_id: str, port: int = 5555) -> bool:
        """
        Enable TCP/IP on device for wireless ADB.
        
        Args:
            device_id: Device ID
            port: Port to enable (default 5555)
            
        Returns:
            True if successful
        """
        exit_code, stdout, stderr = run_command(
            [str(self.adb_path), '-s', device_id, 'tcpip', str(port)],
            timeout=10
        )
        
        if exit_code != 0:
            logger.error(f'Failed to enable tcpip: {stderr}')
            return False
        
        logger.info(f'TCP/IP enabled on device: {device_id}')
        return True
    
    def get_ip_address(self, device_id: str) -> Optional[str]:
        """
        Get device IP address.
        
        Args:
            device_id: Device ID
            
        Returns:
            IP address or None
        """
        output = self._shell_cmd(device_id, 'ifconfig wlan0')
        if not output:
            output = self._shell_cmd(device_id, 'ip addr show wlan0')
        
        if not output:
            return None
        
        match = re.search(r'inet\s+(\d+\.\d+\.\d+\.\d+)', output)
        if match:
            return match.group(1)
        
        return None
