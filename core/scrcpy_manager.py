"""
Scrcpy Manager for Android USB Screen Viewer.
Handles screen mirroring using scrcpy.
"""

import subprocess
from pathlib import Path
from typing import Optional, Callable
import threading
import time

from .logger import get_logger
from .utils import find_scrcpy, run_command

logger = get_logger(__name__)


class ScrcpyManager:
    """Manages scrcpy screen mirroring."""
    
    def __init__(self):
        """Initialize Scrcpy Manager."""
        self.scrcpy_path = find_scrcpy()
        self.process: Optional[subprocess.Popen] = None
        self.is_running = False
        self.device_id: Optional[str] = None
        self._monitor_thread: Optional[threading.Thread] = None
        self._stop_monitor = False
        
        if not self.scrcpy_path:
            logger.warning('Scrcpy executable not found. Screen mirroring will not work.')
        else:
            logger.info(f'Found Scrcpy at: {self.scrcpy_path}')
    
    def is_available(self) -> bool:
        """Check if scrcpy is available."""
        return self.scrcpy_path is not None and self.scrcpy_path.exists()
    
    def get_version(self) -> str:
        """
        Get scrcpy version.
        
        Returns:
            Version string or error message
        """
        if not self.is_available():
            return 'Scrcpy not found'
        
        exit_code, stdout, stderr = run_command([str(self.scrcpy_path), '--version'])
        if exit_code == 0:
            return stdout.strip().split('\n')[0] if stdout else 'Unknown'
        return f'Error: {stderr}'
    
    def start_mirroring(
        self,
        device_id: str,
        window_title: str = 'Android Screen',
        max_size: int = 1280,
        bitrate: int = 8000000,
        fps: int = 60,
        on_error: Optional[Callable[[str], None]] = None,
        window_handle: Optional[int] = None
    ) -> bool:
        """
        Start screen mirroring for a device.
        
        Args:
            device_id: Device ID
            window_title: Window title
            max_size: Maximum screen size
            bitrate: Video bitrate
            fps: Frames per second
            on_error: Error callback function
            window_handle: Parent window handle for embedding (Windows)
            
        Returns:
            True if started successfully
        """
        if not self.is_available():
            logger.error('Scrcpy is not available')
            if on_error:
                on_error('Scrcpy is not installed')
            return False
        
        if self.is_running:
            logger.warning('Scrcpy is already running')
            if on_error:
                on_error('Scrcpy is already running')
            return False
        
        try:
            cmd = [
                str(self.scrcpy_path),
                '-s', device_id,
                '--window-title', window_title,
                '--max-size', str(max_size),
                '--video-bit-rate', str(bitrate // 1000) + 'k',
                '--always-on-top',
            ]
            
            # Add audio support (Android 11+ only, will be ignored on older versions)
            cmd.extend([
                '--audio-codec=aac',
                '--audio-bit-rate=128k',
            ])
            
            logger.info(f'Starting scrcpy with command: {" ".join(cmd)}')
            
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.is_running = True
            self.device_id = device_id
            
            # Start monitoring thread
            self._stop_monitor = False
            self._monitor_thread = threading.Thread(
                target=self._monitor_process,
                args=(on_error,),
                daemon=True
            )
            self._monitor_thread.start()
            
            # Give process time to start and open window
            time.sleep(1.5)
            
            if self.process.poll() is not None:
                stdout, stderr = self.process.communicate()
                error_msg = stderr if stderr else stdout if stdout else "Unknown error"
                logger.error(f'Scrcpy failed to start: {error_msg}')
                self.is_running = False
                if on_error:
                    on_error(f'Scrcpy failed: {error_msg}')
                return False
            
            logger.info(f'Scrcpy started successfully for device: {device_id}')
            return True
        
        except FileNotFoundError:
            logger.error('Scrcpy executable not found')
            if on_error:
                on_error('Scrcpy executable not found')
            return False
        except Exception as e:
            logger.error(f'Error starting scrcpy: {e}')
            self.is_running = False
            self._stop_monitor = True
            if on_error:
                on_error(f'Error starting scrcpy: {str(e)}')
            return False
    
    def stop_mirroring(self) -> bool:
        """
        Stop screen mirroring.
        
        Returns:
            True if stopped successfully
        """
        if not self.is_running or not self.process:
            return True
        
        try:
            self._stop_monitor = True
            
            # Try graceful termination first
            self.process.terminate()
            
            try:
                self.process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                # Force kill if graceful termination fails
                self.process.kill()
                self.process.wait()
            
            # Wait for monitor thread to finish if it exists
            if self._monitor_thread and self._monitor_thread.is_alive():
                try:
                    self._monitor_thread.join(timeout=2)
                except Exception:
                    pass
            
            self.is_running = False
            self.device_id = None
            
            logger.info('Scrcpy stopped')
            return True
        
        except Exception as e:
            logger.error(f'Error stopping scrcpy: {e}')
            return False
    
    def _monitor_process(self, on_error: Optional[Callable[[str], None]]):
        """
        Monitor scrcpy process for errors.
        
        Args:
            on_error: Error callback function
        """
        if not self.process:
            return
        
        while not self._stop_monitor:
            try:
                returncode = self.process.poll()
                
                if returncode is not None and not self._stop_monitor:
                    # Process exited unexpectedly
                    _, stderr = self.process.communicate()
                    logger.error(f'Scrcpy process exited with code {returncode}')
                    self.is_running = False
                    
                    if on_error and stderr:
                        on_error(f'Scrcpy error: {stderr}')
                    
                    break
                
                time.sleep(0.5)
            except Exception as e:
                logger.error(f'Error monitoring scrcpy process: {e}')
                break
    
    def start_recording(
        self,
        device_id: str,
        output_path: Path,
        max_size: int = 1280,
        bitrate: int = 8000000,
        fps: int = 60,
        on_error: Optional[Callable[[str], None]] = None
    ) -> bool:
        """
        Start recording screen to file.
        
        Args:
            device_id: Device ID
            output_path: Output video file path
            max_size: Maximum screen size
            bitrate: Video bitrate
            fps: Frames per second
            on_error: Error callback function
            
        Returns:
            True if started successfully
        """
        if not self.is_available():
            logger.error('Scrcpy is not available')
            if on_error:
                on_error('Scrcpy is not installed')
            return False
        
        if self.is_running:
            logger.warning('Scrcpy is already running')
            if on_error:
                on_error('Scrcpy is already running')
            return False
        
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            cmd = [
                str(self.scrcpy_path),
                '-s', device_id,
                '--record', str(output_path),
                '--max-size', str(max_size),
                '--video-bit-rate', str(bitrate // 1000) + 'k',
                '--window-title', f'Recording: {output_path.name}',
                '--always-on-top',
            ]
            
            # Add audio support (Android 11+ only, will be ignored on older versions)
            cmd.extend([
                '--audio-codec=aac',
                '--audio-bit-rate=128k',
            ])
            
            logger.info(f'Starting recording: {output_path}')
            
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.is_running = True
            self.device_id = device_id
            
            # Start monitoring thread
            self._stop_monitor = False
            self._monitor_thread = threading.Thread(
                target=self._monitor_process,
                args=(on_error,),
                daemon=True
            )
            self._monitor_thread.start()
            
            time.sleep(1.5)
            
            if self.process.poll() is not None:
                stdout, stderr = self.process.communicate()
                error_msg = stderr if stderr else stdout if stdout else "Unknown error"
                logger.error(f'Recording failed to start: {error_msg}')
                self.is_running = False
                if on_error:
                    on_error(f'Recording failed: {error_msg}')
                return False
            
            logger.info(f'Recording started successfully: {output_path}')
            return True
        
        except Exception as e:
            logger.error(f'Error starting recording: {e}')
            self.is_running = False
            if on_error:
                on_error(f'Error starting recording: {str(e)}')
            return False
    
    def stop_recording(self) -> bool:
        """
        Stop recording.
        
        Returns:
            True if stopped successfully
        """
        return self.stop_mirroring()
