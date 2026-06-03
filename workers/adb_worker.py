"""
Worker threads for Android USB Screen Viewer.
Handles background tasks using Qt signals.
"""

from typing import Optional, Callable, List
from PyQt5.QtCore import QThread, pyqtSignal
from pathlib import Path
import time

from core.adb_manager import ADBManager, DeviceInfo
from core.device_manager import DeviceManager
from core.scrcpy_manager import ScrcpyManager
from core.logger import get_logger

logger = get_logger(__name__)


class DeviceMonitorWorker(QThread):
    """Worker thread for device monitoring."""
    
    # Signals
    device_connected = pyqtSignal(str)  # device_id
    device_disconnected = pyqtSignal(str)  # device_id
    device_updated = pyqtSignal(str, DeviceInfo)  # device_id, info
    devices_list_changed = pyqtSignal(list)  # list of device_ids
    
    def __init__(self, device_manager: DeviceManager):
        """
        Initialize device monitor worker.
        
        Args:
            device_manager: Device manager instance
        """
        super().__init__()
        self.device_manager = device_manager
        self._running = False
        self._interval = 3
        self._previous_devices: set = set()
    
    def run(self):
        """Monitor devices in background."""
        self._running = True
        
        while self._running:
            try:
                current_devices = set(self.device_manager.adb.get_devices())
                
                # Detect new devices
                new_devices = current_devices - self._previous_devices
                for device_id in new_devices:
                    logger.info(f'Device connected: {device_id}')
                    self.device_connected.emit(device_id)
                
                # Detect disconnected devices
                disconnected = self._previous_devices - current_devices
                for device_id in disconnected:
                    logger.info(f'Device disconnected: {device_id}')
                    self.device_disconnected.emit(device_id)
                
                # Update device info
                for device_id in current_devices:
                    info = self.device_manager.adb.get_device_info(device_id)
                    if info:
                        self.device_updated.emit(device_id, info)
                
                # Emit list of all devices
                if current_devices != self._previous_devices:
                    self.devices_list_changed.emit(list(current_devices))
                
                self._previous_devices = current_devices
                time.sleep(self._interval)
            
            except Exception as e:
                logger.error(f'Error in device monitor: {e}')
                time.sleep(self._interval)
    
    def stop(self):
        """Stop monitoring."""
        self._running = False
        self.wait()


class ScreenshotWorker(QThread):
    """Worker thread for taking screenshots."""
    
    # Signals
    screenshot_ready = pyqtSignal(Path)  # screenshot_path
    screenshot_error = pyqtSignal(str)  # error_message
    
    def __init__(self, adb_manager: ADBManager, device_id: str, output_path: Path):
        """
        Initialize screenshot worker.
        
        Args:
            adb_manager: ADB manager instance
            device_id: Device ID
            output_path: Output file path
        """
        super().__init__()
        self.adb = adb_manager
        self.device_id = device_id
        self.output_path = output_path
    
    def run(self):
        """Take screenshot in background."""
        try:
            logger.info(f'Taking screenshot for {self.device_id}...')
            
            success = self.adb.take_screenshot(self.device_id, self.output_path)
            
            if success:
                logger.info(f'Screenshot saved: {self.output_path}')
                self.screenshot_ready.emit(self.output_path)
            else:
                self.screenshot_error.emit('Failed to take screenshot')
        
        except Exception as e:
            logger.error(f'Error taking screenshot: {e}')
            self.screenshot_error.emit(str(e))


class RecordingWorker(QThread):
    """Worker thread for screen recording."""
    
    # Signals
    recording_started = pyqtSignal()
    recording_stopped = pyqtSignal(Path)  # output_path
    recording_error = pyqtSignal(str)  # error_message
    recording_time = pyqtSignal(str)  # elapsed_time
    
    def __init__(
        self,
        scrcpy_manager: ScrcpyManager,
        device_id: str,
        output_path: Path
    ):
        """
        Initialize recording worker.
        
        Args:
            scrcpy_manager: Scrcpy manager instance
            device_id: Device ID
            output_path: Output file path
        """
        super().__init__()
        self.scrcpy = scrcpy_manager
        self.device_id = device_id
        self.output_path = output_path
        self._running = False
        self._elapsed_seconds = 0
    
    def run(self):
        """Start recording in background."""
        try:
            logger.info(f'Starting recording for {self.device_id}...')
            
            success = self.scrcpy.start_recording(
                self.device_id,
                self.output_path,
                on_error=self._on_error
            )
            
            if not success:
                self.recording_error.emit('Failed to start recording')
                return
            
            self.recording_started.emit()
            self._running = True
            
            # Emit recording time
            while self._running:
                time.sleep(1)
                self._elapsed_seconds += 1
                minutes = self._elapsed_seconds // 60
                seconds = self._elapsed_seconds % 60
                self.recording_time.emit(f'{minutes:02d}:{seconds:02d}')
        
        except Exception as e:
            logger.error(f'Error during recording: {e}')
            self.recording_error.emit(str(e))
    
    def stop(self):
        """Stop recording."""
        self._running = False
        self.scrcpy.stop_recording()
        self.recording_stopped.emit(self.output_path)
        logger.info(f'Recording stopped: {self.output_path}')
    
    def _on_error(self, error_msg: str):
        """Handle scrcpy error."""
        self._running = False
        self.recording_error.emit(error_msg)


class ADBCommandWorker(QThread):
    """Worker thread for ADB commands."""
    
    # Signals
    command_output = pyqtSignal(str)  # output
    command_error = pyqtSignal(str)  # error_message
    command_complete = pyqtSignal()
    
    def __init__(self, adb_manager: ADBManager, command: Callable):
        """
        Initialize ADB command worker.
        
        Args:
            adb_manager: ADB manager instance
            command: Callable that performs the ADB command
        """
        super().__init__()
        self.adb = adb_manager
        self.command = command
    
    def run(self):
        """Execute command in background."""
        try:
            result = self.command()
            if result:
                self.command_output.emit(str(result))
            self.command_complete.emit()
        except Exception as e:
            logger.error(f'Error executing command: {e}')
            self.command_error.emit(str(e))
