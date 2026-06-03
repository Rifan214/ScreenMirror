"""
File Transfer module for Android USB Screen Viewer.
Handles file push/pull operations.
"""

from pathlib import Path
from typing import Callable, Optional
import threading

from .logger import get_logger
from .adb_manager import ADBManager

logger = get_logger(__name__)


class FileTransferManager:
    """Manages file transfer operations."""
    
    def __init__(self, adb_manager: ADBManager):
        """
        Initialize File Transfer Manager.
        
        Args:
            adb_manager: ADB manager instance
        """
        self.adb = adb_manager
        self._transfer_thread: Optional[threading.Thread] = None
    
    def push_file_async(
        self,
        device_id: str,
        local_path: Path,
        remote_path: str,
        on_complete: Optional[Callable[[bool, str], None]] = None
    ):
        """
        Push file to device asynchronously.
        
        Args:
            device_id: Device ID
            local_path: Local file path
            remote_path: Remote file path
            on_complete: Callback when complete (success, message)
        """
        def transfer():
            try:
                success = self.adb.push_file(device_id, local_path, remote_path)
                if success:
                    message = f'Pushed: {local_path.name}'
                else:
                    message = f'Failed to push: {local_path.name}'
                if on_complete:
                    on_complete(success, message)
            except Exception as e:
                logger.error(f'Error pushing file: {e}')
                if on_complete:
                    on_complete(False, str(e))
        
        self._transfer_thread = threading.Thread(target=transfer, daemon=True)
        self._transfer_thread.start()
    
    def pull_file_async(
        self,
        device_id: str,
        remote_path: str,
        local_path: Path,
        on_complete: Optional[Callable[[bool, str], None]] = None
    ):
        """
        Pull file from device asynchronously.
        
        Args:
            device_id: Device ID
            remote_path: Remote file path
            local_path: Local file path
            on_complete: Callback when complete (success, message)
        """
        def transfer():
            try:
                success = self.adb.pull_file(device_id, remote_path, local_path)
                if success:
                    message = f'Pulled: {local_path.name}'
                else:
                    message = f'Failed to pull from device'
                if on_complete:
                    on_complete(success, message)
            except Exception as e:
                logger.error(f'Error pulling file: {e}')
                if on_complete:
                    on_complete(False, str(e))
        
        self._transfer_thread = threading.Thread(target=transfer, daemon=True)
        self._transfer_thread.start()
    
    def push_file(
        self,
        device_id: str,
        local_path: Path,
        remote_path: str
    ) -> bool:
        """
        Push file to device synchronously.
        
        Args:
            device_id: Device ID
            local_path: Local file path
            remote_path: Remote file path
            
        Returns:
            True if successful
        """
        return self.adb.push_file(device_id, local_path, remote_path)
    
    def pull_file(
        self,
        device_id: str,
        remote_path: str,
        local_path: Path
    ) -> bool:
        """
        Pull file from device synchronously.
        
        Args:
            device_id: Device ID
            remote_path: Remote file path
            local_path: Local file path
            
        Returns:
            True if successful
        """
        return self.adb.pull_file(device_id, remote_path, local_path)
    
    def install_apk(self, device_id: str, apk_path: Path) -> bool:
        """
        Install APK on device.
        
        Args:
            device_id: Device ID
            apk_path: Path to APK file
            
        Returns:
            True if successful
        """
        return self.adb.install_apk(device_id, apk_path)
