"""
Wireless Manager for Android USB Screen Viewer.
Handles wireless ADB connections.
"""

from typing import List, Tuple, Optional
from pathlib import Path
import json
from datetime import datetime

from .logger import get_logger
from .adb_manager import ADBManager
from .utils import validate_ip_address

logger = get_logger(__name__)


class WirelessConnection:
    """Data class for wireless connection."""
    
    def __init__(self, ip: str, port: int = 5555):
        self.ip = ip
        self.port = port
        self.timestamp = datetime.now().isoformat()
    
    def __str__(self):
        return f'{self.ip}:{self.port}'
    
    def to_dict(self):
        return {
            'ip': self.ip,
            'port': self.port,
            'timestamp': self.timestamp
        }


class WirelessManager:
    """Manages wireless ADB connections."""
    
    CONNECTIONS_FILE = Path.home() / '.android_usb_viewer' / 'wireless_connections.json'
    MAX_SAVED_CONNECTIONS = 10
    
    def __init__(self, adb_manager: ADBManager):
        """
        Initialize Wireless Manager.
        
        Args:
            adb_manager: ADB manager instance
        """
        self.adb = adb_manager
        self.saved_connections: List[WirelessConnection] = []
        self._load_connections()
    
    def _load_connections(self):
        """Load saved wireless connections."""
        try:
            if self.CONNECTIONS_FILE.exists():
                with open(self.CONNECTIONS_FILE, 'r') as f:
                    data = json.load(f)
                    self.saved_connections = [
                        WirelessConnection(c['ip'], c.get('port', 5555))
                        for c in data
                    ]
                logger.info(f'Loaded {len(self.saved_connections)} saved connections')
        except Exception as e:
            logger.error(f'Error loading connections: {e}')
            self.saved_connections = []
    
    def _save_connections(self):
        """Save wireless connections to file."""
        try:
            self.CONNECTIONS_FILE.parent.mkdir(parents=True, exist_ok=True)
            with open(self.CONNECTIONS_FILE, 'w') as f:
                data = [c.to_dict() for c in self.saved_connections]
                json.dump(data, f, indent=2)
            logger.info(f'Saved {len(self.saved_connections)} connections')
        except Exception as e:
            logger.error(f'Error saving connections: {e}')
    
    def connect_wireless(
        self,
        device_id: str,
        ip_address: str,
        port: int = 5555,
        save: bool = True
    ) -> Tuple[bool, str]:
        """
        Connect to device via wireless.
        
        Args:
            device_id: Device ID (for TCP/IP enable)
            ip_address: Device IP address
            port: ADB port
            save: Whether to save connection
            
        Returns:
            Tuple of (success, message)
        """
        if not validate_ip_address(ip_address):
            return False, f'Invalid IP address: {ip_address}'
        
        try:
            # First, enable TCP/IP on the device
            logger.info(f'Enabling TCP/IP on device {device_id}...')
            if not self.adb.enable_tcpip(device_id, port):
                return False, 'Failed to enable TCP/IP on device'
            
            # Then connect via wireless
            logger.info(f'Connecting to {ip_address}:{port}...')
            if not self.adb.connect_wireless(ip_address, port):
                return False, f'Failed to connect to {ip_address}:{port}'
            
            # Save connection if requested
            if save:
                connection = WirelessConnection(ip_address, port)
                if connection not in self.saved_connections:
                    self.saved_connections.insert(0, connection)
                    # Keep only recent connections
                    self.saved_connections = self.saved_connections[:self.MAX_SAVED_CONNECTIONS]
                    self._save_connections()
            
            message = f'Connected to {ip_address}:{port}'
            logger.info(message)
            return True, message
        
        except Exception as e:
            error_msg = f'Error connecting wirelessly: {str(e)}'
            logger.error(error_msg)
            return False, error_msg
    
    def disconnect_wireless(self, ip_address: str, port: int = 5555) -> Tuple[bool, str]:
        """
        Disconnect from wireless device.
        
        Args:
            ip_address: Device IP address
            port: ADB port
            
        Returns:
            Tuple of (success, message)
        """
        try:
            if not self.adb.disconnect_wireless(ip_address, port):
                return False, f'Failed to disconnect from {ip_address}:{port}'
            
            message = f'Disconnected from {ip_address}:{port}'
            logger.info(message)
            return True, message
        
        except Exception as e:
            error_msg = f'Error disconnecting: {str(e)}'
            logger.error(error_msg)
            return False, error_msg
    
    def get_saved_connections(self) -> List[WirelessConnection]:
        """
        Get list of saved connections.
        
        Returns:
            List of saved wireless connections
        """
        return self.saved_connections.copy()
    
    def remove_saved_connection(self, ip_address: str, port: int = 5555) -> bool:
        """
        Remove a saved connection.
        
        Args:
            ip_address: Device IP address
            port: ADB port
            
        Returns:
            True if removed
        """
        connection_str = f'{ip_address}:{port}'
        self.saved_connections = [
            c for c in self.saved_connections
            if str(c) != connection_str
        ]
        self._save_connections()
        return True
    
    def clear_saved_connections(self) -> bool:
        """
        Clear all saved connections.
        
        Returns:
            True if cleared
        """
        self.saved_connections = []
        self._save_connections()
        logger.info('Cleared all saved connections')
        return True
