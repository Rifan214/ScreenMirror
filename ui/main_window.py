"""
Main Window for Android USB Screen Viewer.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter, QMessageBox,
    QFileDialog, QAction, QMenu
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer, QSize
from PyQt5.QtGui import QIcon, QFont
from pathlib import Path
from datetime import datetime

from core.adb_manager import ADBManager, DeviceInfo
from core.device_manager import DeviceManager
from core.scrcpy_manager import ScrcpyManager
from core.wireless_manager import WirelessManager
from core.file_transfer import FileTransferManager
from core.logger import get_logger
from ui.styles import get_dark_stylesheet
from ui.device_panel import DevicePanel
from ui.control_panel import ControlPanel
from ui.mirror_panel import MirrorPanel
from ui.log_panel import LogPanel
from ui.toolbar import Toolbar
from ui.settings_dialog import SettingsDialog
from workers.adb_worker import DeviceMonitorWorker, ScreenshotWorker, RecordingWorker

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        """Initialize Main Window."""
        super().__init__()
        self.setWindowTitle('Android USB Screen Viewer')
        self.setMinimumSize(1200, 800)
        
        # Initialize managers
        self.adb = ADBManager()
        self.device_manager = DeviceManager(self.adb)
        self.scrcpy = ScrcpyManager()
        self.wireless_manager = WirelessManager(self.adb)
        self.file_transfer = FileTransferManager(self.adb)
        
        # Settings
        self.settings = {
            'max_size': 1280,
            'bitrate': 8000000,
            'fps': 60,
            'record_bitrate': 8000000,
            'codec': 'H.264',
            'auto_refresh': True,
            'monitor_interval': 3,
        }
        
        # Active device
        self.active_device = None
        
        # Workers
        self.monitor_worker = None
        self.recording_worker = None
        
        self.init_ui()
        self.setup_connections()
        self.start_monitoring()
        
        # Apply stylesheet
        self.setStyleSheet(get_dark_stylesheet())
    
    def init_ui(self):
        """Initialize UI components."""
        # Create central widget
        central_widget = QWidget()
        central_layout = QVBoxLayout()
        
        # Toolbar
        self.toolbar = Toolbar()
        self.addToolBar(self.toolbar)
        
        # Main splitter (left panel | mirror area | right panel)
        main_splitter = QSplitter(Qt.Horizontal)
        
        # Left panel (device list)
        self.device_panel = DevicePanel()
        main_splitter.addWidget(self.device_panel)
        
        # Center panel (mirror + control)
        center_splitter = QSplitter(Qt.Vertical)
        
        self.mirror_panel = MirrorPanel()
        center_splitter.addWidget(self.mirror_panel)
        
        self.control_panel = ControlPanel()
        center_splitter.addWidget(self.control_panel)
        center_splitter.setStretchFactor(0, 3)
        center_splitter.setStretchFactor(1, 1)
        
        main_splitter.addWidget(center_splitter)
        
        # Right panel (logs)
        self.log_panel = LogPanel()
        main_splitter.addWidget(self.log_panel)
        
        main_splitter.setStretchFactor(0, 0)
        main_splitter.setStretchFactor(1, 1)
        main_splitter.setStretchFactor(2, 0)
        
        central_layout.addWidget(main_splitter)
        central_widget.setLayout(central_layout)
        self.setCentralWidget(central_widget)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Status bar
        self.statusBar().showMessage('Ready')
    
    def create_menu_bar(self):
        """Create menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('File')
        
        open_action = QAction('Open Screenshot...', self)
        open_action.triggered.connect(self.open_screenshot)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction('Exit', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Device menu
        device_menu = menubar.addMenu('Device')
        
        refresh_action = QAction('Refresh Devices', self)
        refresh_action.triggered.connect(self.refresh_devices)
        device_menu.addAction(refresh_action)
        
        device_menu.addSeparator()
        
        push_file_action = QAction('Push File...', self)
        push_file_action.triggered.connect(self.push_file_dialog)
        device_menu.addAction(push_file_action)
        
        pull_file_action = QAction('Pull File...', self)
        pull_file_action.triggered.connect(self.pull_file_dialog)
        device_menu.addAction(pull_file_action)
        
        install_apk_action = QAction('Install APK...', self)
        install_apk_action.triggered.connect(self.install_apk_dialog)
        device_menu.addAction(install_apk_action)
        
        # Tools menu
        tools_menu = menubar.addMenu('Tools')
        
        check_adb_action = QAction('Check ADB', self)
        check_adb_action.triggered.connect(self.check_adb)
        tools_menu.addAction(check_adb_action)
        
        check_scrcpy_action = QAction('Check scrcpy', self)
        check_scrcpy_action.triggered.connect(self.check_scrcpy)
        tools_menu.addAction(check_scrcpy_action)
        
        tools_menu.addSeparator()
        
        settings_action = QAction('Settings...', self)
        settings_action.triggered.connect(self.open_settings)
        tools_menu.addAction(settings_action)
        
        # Help menu
        help_menu = menubar.addMenu('Help')
        
        about_action = QAction('About', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_connections(self):
        """Setup signal/slot connections."""
        # Device panel
        self.device_panel.device_selected.connect(self.on_device_selected)
        self.device_panel.refresh_requested.connect(self.refresh_devices)
        
        # Mirror panel
        self.mirror_panel.mirroring_started.connect(self.start_mirroring)
        self.mirror_panel.mirroring_stopped.connect(self.stop_mirroring)
        self.mirror_panel.recording_started.connect(self.start_recording)
        self.mirror_panel.recording_stopped.connect(self.stop_recording)
        self.mirror_panel.screenshot_taken.connect(self.take_screenshot)
        
        # Control panel
        self.control_panel.home_pressed.connect(self.send_home)
        self.control_panel.back_pressed.connect(self.send_back)
        self.control_panel.recent_apps_pressed.connect(self.send_recent_apps)
        self.control_panel.power_pressed.connect(self.send_power)
        self.control_panel.volume_up_pressed.connect(self.send_volume_up)
        self.control_panel.volume_down_pressed.connect(self.send_volume_down)
        self.control_panel.rotate_pressed.connect(self.send_rotate)
        self.control_panel.lock_screen_pressed.connect(self.send_lock_screen)
        
        # Toolbar
        self.toolbar.check_adb.connect(self.check_adb)
        self.toolbar.check_scrcpy.connect(self.check_scrcpy)
        self.toolbar.connect_wireless.connect(self.connect_wireless)
    
    def start_monitoring(self):
        """Start device monitoring."""
        self.monitor_worker = DeviceMonitorWorker(self.device_manager)
        self.monitor_worker.device_connected.connect(self.on_device_connected)
        self.monitor_worker.device_disconnected.connect(self.on_device_disconnected)
        self.monitor_worker.device_updated.connect(self.on_device_updated)
        self.monitor_worker.start()
        logger.info('Device monitoring started')
    
    def on_device_selected(self, device_id: str):
        """Handle device selection."""
        self.active_device = device_id
        self.device_manager.set_active_device(device_id)
        self.control_panel.set_enabled(True)
        self.mirror_panel.set_enabled(True)
        self.statusBar().showMessage(f'Selected device: {device_id}')
        logger.info(f'Device selected: {device_id}')
    
    def on_device_connected(self, device_id: str):
        """Handle device connection."""
        logger.info(f'Device connected: {device_id}')
        info = self.adb.get_device_info(device_id)
        if info:
            self.device_panel.add_device(device_id, info)
            self.statusBar().showMessage(f'Device connected: {device_id}')
    
    def on_device_disconnected(self, device_id: str):
        """Handle device disconnection."""
        logger.info(f'Device disconnected: {device_id}')
        self.device_panel.remove_device(device_id)
        if self.active_device == device_id:
            self.stop_mirroring()
            self.active_device = None
            self.control_panel.set_enabled(False)
            self.mirror_panel.set_enabled(False)
        self.statusBar().showMessage(f'Device disconnected: {device_id}')
    
    def on_device_updated(self, device_id: str, info: DeviceInfo):
        """Handle device update."""
        self.device_panel.update_device_info(device_id, info)
    
    def refresh_devices(self):
        """Refresh device list."""
        devices = self.device_manager.refresh_devices()
        self.device_panel.update_devices(self.device_manager.devices)
        self.statusBar().showMessage(f'Found {len(devices)} device(s)')
        logger.info(f'Device list refreshed: {len(devices)} device(s)')
    
    def start_mirroring(self):
        """Start screen mirroring."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            self.mirror_panel.stop_mirroring()
            return
        
        logger.info(f'Starting mirror for {self.active_device}...')
        self.statusBar().showMessage(f'Starting mirror: {self.active_device}')
        
        success = self.scrcpy.start_mirroring(
            self.active_device,
            window_title=f'Android Screen - {self.active_device}',
            max_size=self.settings['max_size'],
            bitrate=self.settings['bitrate'],
            fps=self.settings['fps'],
            on_error=self.on_mirror_error
        )
        
        if not success:
            self.mirror_panel.stop_mirroring()
            logger.error('Failed to start mirroring')
    
    def stop_mirroring(self):
        """Stop screen mirroring."""
        if self.scrcpy.is_running:
            self.scrcpy.stop_mirroring()
            logger.info('Mirror stopped')
            self.statusBar().showMessage('Mirror stopped')
    
    def start_recording(self):
        """Start screen recording."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            self.mirror_panel.stop_recording()
            return
        
        recordings_dir = Path(__file__).parent / 'recordings'
        recordings_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = recordings_dir / f'recording_{self.active_device}_{timestamp}.mp4'
        
        logger.info(f'Starting recording: {output_file}')
        
        self.recording_worker = RecordingWorker(
            self.scrcpy,
            self.active_device,
            output_file
        )
        self.recording_worker.recording_time.connect(self.mirror_panel.update_timer)
        self.recording_worker.recording_error.connect(self.on_recording_error)
        self.recording_worker.start()
        
        self.statusBar().showMessage(f'Recording: {output_file.name}')
    
    def stop_recording(self):
        """Stop screen recording."""
        if self.recording_worker:
            self.recording_worker.stop()
            logger.info('Recording stopped')
            self.statusBar().showMessage('Recording stopped')
    
    def take_screenshot(self):
        """Take device screenshot."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            return
        
        screenshots_dir = Path(__file__).parent / 'screenshots'
        screenshots_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = screenshots_dir / f'screenshot_{self.active_device}_{timestamp}.png'
        
        logger.info(f'Taking screenshot: {output_file}')
        
        worker = ScreenshotWorker(self.adb, self.active_device, output_file)
        worker.screenshot_ready.connect(lambda path: self.on_screenshot_ready(path))
        worker.screenshot_error.connect(self.on_screenshot_error)
        worker.start()
    
    def on_screenshot_ready(self, path: Path):
        """Handle screenshot ready."""
        logger.info(f'Screenshot saved: {path}')
        self.statusBar().showMessage(f'Screenshot saved: {path.name}')
        QMessageBox.information(self, 'Success', f'Screenshot saved: {path}')
    
    def on_screenshot_error(self, error: str):
        """Handle screenshot error."""
        logger.error(f'Screenshot error: {error}')
        QMessageBox.critical(self, 'Error', f'Failed to take screenshot: {error}')
    
    def on_mirror_error(self, error: str):
        """Handle mirror error."""
        logger.error(f'Mirror error: {error}')
        self.mirror_panel.stop_mirroring()
        QMessageBox.critical(self, 'Mirror Error', f'Mirroring failed: {error}')
    
    def on_recording_error(self, error: str):
        """Handle recording error."""
        logger.error(f'Recording error: {error}')
        self.mirror_panel.stop_recording()
        QMessageBox.critical(self, 'Recording Error', f'Recording failed: {error}')
    
    # Device control methods
    def send_home(self):
        """Send HOME key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 3)  # KEYCODE_HOME
            logger.info('HOME key sent')
    
    def send_back(self):
        """Send BACK key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 4)  # KEYCODE_BACK
            logger.info('BACK key sent')
    
    def send_recent_apps(self):
        """Send RECENT APPS key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 187)  # KEYCODE_APP_SWITCH
            logger.info('RECENT APPS key sent')
    
    def send_power(self):
        """Send POWER key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 26)  # KEYCODE_POWER
            logger.info('POWER key sent')
    
    def send_volume_up(self):
        """Send VOLUME UP key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 24)  # KEYCODE_VOLUME_UP
            logger.info('VOLUME UP key sent')
    
    def send_volume_down(self):
        """Send VOLUME DOWN key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 25)  # KEYCODE_VOLUME_DOWN
            logger.info('VOLUME DOWN key sent')
    
    def send_rotate(self):
        """Send ROTATE key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 1)  # Rotate
            logger.info('ROTATE key sent')
    
    def send_lock_screen(self):
        """Send LOCK SCREEN key."""
        if self.active_device:
            self.adb.input_keyevent(self.active_device, 26)  # KEYCODE_POWER
            logger.info('LOCK SCREEN command sent')
    
    # File transfer methods
    def push_file_dialog(self):
        """Show push file dialog."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            return
        
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            'Select file to push',
            str(Path.home())
        )
        
        if file_path:
            remote_path = f'/sdcard/Download/{Path(file_path).name}'
            success = self.file_transfer.push_file(
                self.active_device,
                Path(file_path),
                remote_path
            )
            
            if success:
                QMessageBox.information(self, 'Success', f'File pushed to {remote_path}')
            else:
                QMessageBox.critical(self, 'Error', 'Failed to push file')
    
    def pull_file_dialog(self):
        """Show pull file dialog."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            return
        
        remote_path, ok = self._get_text_input(
            'Pull File',
            'Enter remote file path:',
            '/sdcard/Download/file.txt'
        )
        
        if ok and remote_path:
            local_path = Path.home() / 'Downloads' / Path(remote_path).name
            success = self.file_transfer.pull_file(
                self.active_device,
                remote_path,
                local_path
            )
            
            if success:
                QMessageBox.information(self, 'Success', f'File pulled to {local_path}')
            else:
                QMessageBox.critical(self, 'Error', 'Failed to pull file')
    
    def install_apk_dialog(self):
        """Show install APK dialog."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            return
        
        apk_path, _ = QFileDialog.getOpenFileName(
            self,
            'Select APK file',
            str(Path.home()),
            'APK Files (*.apk)'
        )
        
        if apk_path:
            success = self.file_transfer.install_apk(self.active_device, Path(apk_path))
            if success:
                QMessageBox.information(self, 'Success', f'APK installed')
            else:
                QMessageBox.critical(self, 'Error', 'Failed to install APK')
    
    # Tool methods
    def check_adb(self):
        """Check ADB availability."""
        if self.adb.is_available():
            version = self.adb.get_version()
            QMessageBox.information(self, 'ADB Status', f'ADB is available\n{version}')
        else:
            QMessageBox.critical(self, 'ADB Status', 'ADB is not available\nPlease install Android SDK Platform Tools')
    
    def check_scrcpy(self):
        """Check scrcpy availability."""
        if self.scrcpy.is_available():
            version = self.scrcpy.get_version()
            QMessageBox.information(self, 'scrcpy Status', f'scrcpy is available\n{version}')
        else:
            QMessageBox.critical(self, 'scrcpy Status', 'scrcpy is not available\nPlease install scrcpy')
    
    def connect_wireless(self, ip_address: str):
        """Connect wireless device."""
        if not self.active_device:
            QMessageBox.warning(self, 'Error', 'Please select a device first')
            return
        
        success, message = self.wireless_manager.connect_wireless(
            self.active_device,
            ip_address
        )
        
        if success:
            QMessageBox.information(self, 'Success', message)
            self.refresh_devices()
        else:
            QMessageBox.critical(self, 'Error', message)
    
    # Settings
    def open_settings(self):
        """Open settings dialog."""
        dialog = SettingsDialog(self)
        if dialog.exec_():
            self.settings = dialog.get_settings()
            logger.info('Settings updated')
    
    def open_screenshot(self):
        """Open screenshot file."""
        screenshots_dir = Path(__file__).parent / 'screenshots'
        if screenshots_dir.exists():
            import subprocess
            subprocess.Popen(['explorer', str(screenshots_dir)])
    
    # Help
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            'About',
            'Android USB Screen Viewer\nVersion 1.0\n\nControl and mirror your Android device from your computer.'
        )
    
    def _get_text_input(self, title: str, label: str, default: str):
        """Get text input from user."""
        from PyQt5.QtWidgets import QInputDialog
        return QInputDialog.getText(self, title, label, text=default)
    
    def closeEvent(self, event):
        """Handle window close event."""
        if self.mirror_panel.is_mirroring:
            reply = QMessageBox.question(
                self,
                'Confirm Exit',
                'Mirroring is active. Exit anyway?',
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.No:
                event.ignore()
                return
            self.stop_mirroring()
        
        if self.mirror_panel.is_recording:
            self.stop_recording()
        
        if self.monitor_worker:
            self.monitor_worker.stop()
        
        event.accept()
        logger.info('Application closed')
