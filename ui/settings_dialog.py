"""
Settings Dialog for Android USB Screen Viewer.
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QGroupBox, QLabel,
    QSpinBox, QCheckBox, QPushButton, QComboBox, QTabWidget, QWidget
)
from PyQt5.QtCore import Qt
from . import styles


class SettingsDialog(QDialog):
    """Settings dialog for application configuration."""
    
    def __init__(self, parent=None):
        """
        Initialize Settings Dialog.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.setWindowTitle('Settings')
        self.setModal(True)
        self.setMinimumWidth(400)
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        
        # Tab widget
        tabs = QTabWidget()
        
        # Mirror settings tab
        mirror_widget = QWidget()
        mirror_layout = QVBoxLayout()
        
        mirror_group = QGroupBox('Screen Mirroring')
        mirror_group_layout = QVBoxLayout()
        
        mirror_group_layout.addWidget(QLabel('Max Screen Size:'))
        self.max_size_spin = QSpinBox()
        self.max_size_spin.setMinimum(480)
        self.max_size_spin.setMaximum(4096)
        self.max_size_spin.setValue(1280)
        self.max_size_spin.setSuffix(' px')
        mirror_group_layout.addWidget(self.max_size_spin)
        
        mirror_group_layout.addWidget(QLabel('Bitrate:'))
        self.bitrate_combo = QComboBox()
        self.bitrate_combo.addItems(['4 Mbps', '8 Mbps', '12 Mbps', '16 Mbps', '20 Mbps'])
        self.bitrate_combo.setCurrentText('8 Mbps')
        mirror_group_layout.addWidget(self.bitrate_combo)
        
        mirror_group_layout.addWidget(QLabel('FPS:'))
        self.fps_spin = QSpinBox()
        self.fps_spin.setMinimum(10)
        self.fps_spin.setMaximum(120)
        self.fps_spin.setValue(60)
        mirror_group_layout.addWidget(self.fps_spin)
        
        mirror_group.setLayout(mirror_group_layout)
        mirror_layout.addWidget(mirror_group)
        mirror_layout.addStretch()
        mirror_widget.setLayout(mirror_layout)
        tabs.addTab(mirror_widget, 'Mirroring')
        
        # Recording settings tab
        recording_widget = QWidget()
        recording_layout = QVBoxLayout()
        
        recording_group = QGroupBox('Recording')
        recording_group_layout = QVBoxLayout()
        
        recording_group_layout.addWidget(QLabel('Video Codec:'))
        self.codec_combo = QComboBox()
        self.codec_combo.addItems(['H.264', 'H.265'])
        recording_group_layout.addWidget(self.codec_combo)
        
        recording_group_layout.addWidget(QLabel('Recording Bitrate:'))
        self.record_bitrate_combo = QComboBox()
        self.record_bitrate_combo.addItems(['4 Mbps', '8 Mbps', '12 Mbps', '16 Mbps'])
        self.record_bitrate_combo.setCurrentText('8 Mbps')
        recording_group_layout.addWidget(self.record_bitrate_combo)
        
        recording_group.setLayout(recording_group_layout)
        recording_layout.addWidget(recording_group)
        recording_layout.addStretch()
        recording_widget.setLayout(recording_layout)
        tabs.addTab(recording_widget, 'Recording')
        
        # General settings tab
        general_widget = QWidget()
        general_layout = QVBoxLayout()
        
        general_group = QGroupBox('General')
        general_group_layout = QVBoxLayout()
        
        self.auto_refresh_check = QCheckBox('Auto-refresh device list')
        self.auto_refresh_check.setChecked(True)
        general_group_layout.addWidget(self.auto_refresh_check)
        
        self.stay_awake_check = QCheckBox('Keep device screen on')
        self.stay_awake_check.setChecked(False)
        general_group_layout.addWidget(self.stay_awake_check)
        
        self.show_touches_check = QCheckBox('Show touch events')
        self.show_touches_check.setChecked(False)
        general_group_layout.addWidget(self.show_touches_check)
        
        general_group_layout.addWidget(QLabel('Device Monitor Interval (seconds):'))
        self.monitor_interval_spin = QSpinBox()
        self.monitor_interval_spin.setMinimum(1)
        self.monitor_interval_spin.setMaximum(60)
        self.monitor_interval_spin.setValue(3)
        general_group_layout.addWidget(self.monitor_interval_spin)
        
        general_group.setLayout(general_group_layout)
        general_layout.addWidget(general_group)
        general_layout.addStretch()
        general_widget.setLayout(general_layout)
        tabs.addTab(general_widget, 'General')
        
        layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        ok_btn = QPushButton('OK')
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton('Cancel')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def get_settings(self) -> dict:
        """
        Get current settings.
        
        Returns:
            Dictionary of settings
        """
        return {
            'max_size': self.max_size_spin.value(),
            'bitrate': int(self.bitrate_combo.currentText().split()[0]) * 1000000,
            'fps': self.fps_spin.value(),
            'record_bitrate': int(self.record_bitrate_combo.currentText().split()[0]) * 1000000,
            'codec': self.codec_combo.currentText(),
            'auto_refresh': self.auto_refresh_check.isChecked(),
            'stay_awake': self.stay_awake_check.isChecked(),
            'show_touches': self.show_touches_check.isChecked(),
            'monitor_interval': self.monitor_interval_spin.value(),
        }
