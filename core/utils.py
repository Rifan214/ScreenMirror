"""
Utility functions for Android USB Screen Viewer.
"""

import subprocess
import shutil
from pathlib import Path
from typing import Optional, List, Tuple
import socket
import re


def find_adb() -> Optional[Path]:
    """
    Find ADB executable in the system.
    
    Returns:
        Path to adb executable or None if not found
    """
    # Check in tools directory first
    tools_adb = Path(__file__).parent.parent / 'tools' / 'adb.exe'
    if tools_adb.exists():
        return tools_adb
    
    # Check in system PATH
    adb_path = shutil.which('adb')
    if adb_path:
        return Path(adb_path)
    
    return None


def find_scrcpy() -> Optional[Path]:
    """
    Find scrcpy executable in the system.
    
    Returns:
        Path to scrcpy executable or None if not found
    """
    # Check in tools directory first
    tools_scrcpy = Path(__file__).parent.parent / 'tools' / 'scrcpy.exe'
    if tools_scrcpy.exists():
        return tools_scrcpy
    
    # Check in system PATH
    scrcpy_path = shutil.which('scrcpy')
    if scrcpy_path:
        return Path(scrcpy_path)
    
    return None


def is_port_available(port: int) -> bool:
    """
    Check if a port is available.
    
    Args:
        port: Port number to check
        
    Returns:
        True if port is available, False otherwise
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('127.0.0.1', port))
            return True
        except OSError:
            return False


def validate_ip_address(ip: str) -> bool:
    """
    Validate IP address format.
    
    Args:
        ip: IP address string
        
    Returns:
        True if valid IP format, False otherwise
    """
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if not re.match(pattern, ip):
        return False
    
    parts = ip.split('.')
    return all(0 <= int(part) <= 255 for part in parts)


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename by removing invalid characters.
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    invalid_chars = r'[<>:"/\\|?*]'
    return re.sub(invalid_chars, '', filename)


def format_bytes(bytes_value: int) -> str:
    """
    Format bytes into human-readable format.
    
    Args:
        bytes_value: Number of bytes
        
    Returns:
        Formatted string (KB, MB, GB)
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.2f} TB"


def parse_adb_output(output: str) -> List[str]:
    """
    Parse ADB output to extract device IDs.
    
    Args:
        output: Raw ADB output
        
    Returns:
        List of device IDs
    """
    devices = []
    lines = output.strip().split('\n')
    
    for line in lines:
        if line.strip() and not line.startswith('List of attached devices'):
            parts = line.split('\t')
            if len(parts) >= 2:
                device_id = parts[0].strip()
                status = parts[1].strip()
                if device_id and device_id != '*':
                    devices.append(device_id)
    
    return devices


def run_command(
    cmd: List[str],
    timeout: Optional[int] = 10,
    capture_output: bool = True,
) -> Tuple[int, str, str]:
    """
    Run a command and return exit code, stdout, stderr.
    
    Args:
        cmd: Command as list of strings
        timeout: Timeout in seconds
        capture_output: Whether to capture output
        
    Returns:
        Tuple of (exit_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=capture_output,
            timeout=timeout,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, '', 'Command timed out'
    except FileNotFoundError:
        return -1, '', f'Command not found: {cmd[0]}'
    except Exception as e:
        return -1, '', str(e)


def get_adb_devices() -> List[str]:
    """
    Get list of connected ADB devices.
    
    Returns:
        List of device IDs
    """
    adb_path = find_adb()
    if not adb_path:
        return []
    
    exit_code, stdout, _ = run_command([str(adb_path), 'devices'])
    if exit_code == 0:
        return parse_adb_output(stdout)
    
    return []
