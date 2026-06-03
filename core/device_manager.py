"""
Device Manager for Android USB Screen Viewer.
Handles device management and monitoring.
"""

from typing import List, Optional, Dict, Callable
import threading
import time

from .logger import get_logger
from .adb_manager import ADBManager, DeviceInfo

logger = get_logger(__name__)


class DeviceManager:
    """Manages device detection and monitoring."""
    
    def __init__(self, adb_manager: ADBManager):
        """
        Initialize Device Manager.
        
        Args:
            adb_manager: ADB manager instance
        """
        self.adb = adb_manager
        self.devices: Dict[str, DeviceInfo] = {}
        self.active_device: Optional[str] = None
        self._monitor_thread: Optional[threading.Thread] = None
        self._stop_monitor = False
        self._callbacks: List[Callable[[str, List[str]], None]] = []
    
    def register_device_change_callback(self, callback: Callable[[str, List[str]], None]):
        """
        Register callback for device changes.
        
        Args:
            callback: Function to call with (event_type, device_ids)
                      event_type: 'connected', 'disconnected', 'updated'
        """
        self._callbacks.append(callback)
    
    def start_monitoring(self, interval: int = 3):
        """
        Start device monitoring.
        
        Args:
            interval: Monitoring interval in seconds
        """
        if self._monitor_thread and self._monitor_thread.is_alive():
            return
        
        self._stop_monitor = False
        self._monitor_thread = threading.Thread(
            target=self._monitor_devices,
            args=(interval,),
            daemon=True
        )
        self._monitor_thread.start()
        logger.info('Device monitoring started')
    
    def stop_monitoring(self):
        """Stop device monitoring."""
        self._stop_monitor = True
        if self._monitor_thread:
            self._monitor_thread.join(timeout=5)
        logger.info('Device monitoring stopped')
    
    def _monitor_devices(self, interval: int):
        """
        Monitor device connections.
        
        Args:
            interval: Monitoring interval in seconds
        """
        previous_devices = set()
        
        while not self._stop_monitor:
            try:
                current_devices = set(self.adb.get_devices())
                
                # Detect new devices
                new_devices = current_devices - previous_devices
                if new_devices:
                    logger.info(f'New devices detected: {new_devices}')
                    for device_id in new_devices:
                        self._update_device_info(device_id)
                    self._notify_callbacks('connected', list(new_devices))
                
                # Detect disconnected devices
                disconnected_devices = previous_devices - current_devices
                if disconnected_devices:
                    logger.info(f'Devices disconnected: {disconnected_devices}')
                    for device_id in disconnected_devices:
                        if device_id in self.devices:
                            del self.devices[device_id]
                        if self.active_device == device_id:
                            self.active_device = None
                    self._notify_callbacks('disconnected', list(disconnected_devices))
                
                # Update existing devices
                for device_id in current_devices:
                    if device_id in self.devices:
                        self._update_device_info(device_id)
                
                previous_devices = current_devices
                time.sleep(interval)
            
            except Exception as e:
                logger.error(f'Error monitoring devices: {e}')
                time.sleep(interval)
    
    def _update_device_info(self, device_id: str):
        """
        Update device information.
        
        Args:
            device_id: Device ID
        """
        try:
            info = self.adb.get_device_info(device_id)
            if info:
                self.devices[device_id] = info
                logger.debug(f'Updated device info: {device_id}')
        except Exception as e:
            logger.error(f'Error updating device info for {device_id}: {e}')
    
    def _notify_callbacks(self, event_type: str, device_ids: List[str]):
        """
        Notify callbacks of device changes.
        
        Args:
            event_type: Type of event
            device_ids: List of device IDs
        """
        for callback in self._callbacks:
            try:
                callback(event_type, device_ids)
            except Exception as e:
                logger.error(f'Error in device change callback: {e}')
    
    def get_all_devices(self) -> List[str]:
        """
        Get list of all connected devices.
        
        Returns:
            List of device IDs
        """
        return list(self.devices.keys())
    
    def get_device_info(self, device_id: str) -> Optional[DeviceInfo]:
        """
        Get device information.
        
        Args:
            device_id: Device ID
            
        Returns:
            Device info or None
        """
        return self.devices.get(device_id)
    
    def set_active_device(self, device_id: str) -> bool:
        """
        Set active device.
        
        Args:
            device_id: Device ID
            
        Returns:
            True if set successfully
        """
        if device_id not in self.devices:
            logger.error(f'Device not found: {device_id}')
            return False
        
        self.active_device = device_id
        logger.info(f'Active device set to: {device_id}')
        return True
    
    def get_active_device(self) -> Optional[str]:
        """
        Get active device ID.
        
        Returns:
            Device ID or None
        """
        return self.active_device
    
    def refresh_devices(self) -> List[str]:
        """
        Refresh device list immediately.
        
        Returns:
            List of current device IDs
        """
        device_ids = self.adb.get_devices()
        
        # Remove disconnected devices
        to_remove = [d for d in self.devices if d not in device_ids]
        for device_id in to_remove:
            del self.devices[device_id]
            if self.active_device == device_id:
                self.active_device = None
        
        # Add or update devices
        for device_id in device_ids:
            self._update_device_info(device_id)
        
        return device_ids
