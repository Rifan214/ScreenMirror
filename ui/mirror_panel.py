"""
Mirror Panel UI for Android USB Screen Viewer.
Displays the mirrored Android screen.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import pyqtSignal, Qt, QTimer
from PyQt5.QtGui import QPixmap, QImage
from pathlib import Path

from . import styles


class MirrorPanel(QWidget):
    """Panel for displaying screen mirror."""
    
    mirroring_started = pyqtSignal()
    mirroring_stopped = pyqtSignal()
    recording_started = pyqtSignal()
    recording_stopped = pyqtSignal()
    screenshot_taken = pyqtSignal()
    
    def __init__(self, parent=None):
        """
        Initialize Mirror Panel.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.is_mirroring = False
        self.is_recording = False
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        
        # Mirror display area
        self.mirror_label = QLabel()
        self.mirror_label.setAlignment(Qt.AlignCenter)
        self.mirror_label.setStyleSheet('background-color: #1a1a1a; border: 1px solid #333;')
        self.mirror_label.setMinimumHeight(300)
        placeholder_text = QPixmap(400, 300)
        placeholder_text.fill(Qt.black)
        self.mirror_label.setPixmap(placeholder_text)
        layout.addWidget(self.mirror_label)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        # Mirror buttons
        self.mirror_btn = QPushButton('Start Mirror')
        self.mirror_btn.clicked.connect(self._on_mirror_toggle)
        button_layout.addWidget(self.mirror_btn)
        
        # Recording buttons
        self.record_btn = QPushButton('Start Recording')
        self.record_btn.clicked.connect(self._on_record_toggle)
        button_layout.addWidget(self.record_btn)
        
        # Screenshot button
        screenshot_btn = QPushButton('Screenshot')
        screenshot_btn.clicked.connect(self.screenshot_taken.emit)
        button_layout.addWidget(screenshot_btn)
        
        # Status label
        self.status_label = QLabel('Status: Idle')
        button_layout.addWidget(self.status_label)
        
        layout.addLayout(button_layout)
        
        # Recording timer
        self.timer_label = QLabel('00:00')
        self.timer_label.setFont(styles.TITLE_FONT)
        self.timer_label.setAlignment(Qt.AlignCenter)
        self.timer_label.hide()
        layout.addWidget(self.timer_label)
        
        self.setLayout(layout)
    
    def start_mirroring(self):
        """Start mirroring."""
        self.is_mirroring = True
        self.mirror_btn.setText('Stop Mirror')
        self.mirror_btn.setStyleSheet('background-color: #f44336;')
        self.status_label.setText('Status: Mirroring...')
        self.mirroring_started.emit()
    
    def stop_mirroring(self):
        """Stop mirroring."""
        self.is_mirroring = False
        self.mirror_btn.setText('Start Mirror')
        self.mirror_btn.setStyleSheet('')
        self.status_label.setText('Status: Idle')
        self.mirroring_stopped.emit()
    
    def start_recording(self):
        """Start recording."""
        self.is_recording = True
        self.record_btn.setText('Stop Recording')
        self.record_btn.setStyleSheet('background-color: #f44336;')
        self.timer_label.show()
        self.status_label.setText('Status: Recording...')
        self.recording_started.emit()
    
    def stop_recording(self):
        """Stop recording."""
        self.is_recording = False
        self.record_btn.setText('Start Recording')
        self.record_btn.setStyleSheet('')
        self.timer_label.hide()
        self.timer_label.setText('00:00')
        self.status_label.setText('Status: Idle')
        self.recording_stopped.emit()
    
    def update_timer(self, time_str: str):
        """
        Update recording timer.
        
        Args:
            time_str: Time string (MM:SS)
        """
        self.timer_label.setText(time_str)
    
    def set_enabled(self, enabled: bool):
        """
        Enable/disable controls.
        
        Args:
            enabled: Whether to enable
        """
        if not enabled:
            self.mirror_btn.setEnabled(False)
            self.record_btn.setEnabled(False)
        else:
            self.mirror_btn.setEnabled(True)
            self.record_btn.setEnabled(True)
    
    def _on_mirror_toggle(self):
        """Toggle mirroring."""
        if self.is_mirroring:
            self.stop_mirroring()
        else:
            self.start_mirroring()
    
    def _on_record_toggle(self):
        """Toggle recording."""
        if self.is_recording:
            self.stop_recording()
        else:
            self.start_recording()
