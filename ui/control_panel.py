"""
Control Panel UI for Android USB Screen Viewer.
Provides device control buttons.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QGroupBox, QSlider
)
from PyQt5.QtCore import pyqtSignal

from . import styles


class ControlPanel(QWidget):
    """Panel for device control buttons."""
    
    # Signals
    home_pressed = pyqtSignal()
    back_pressed = pyqtSignal()
    recent_apps_pressed = pyqtSignal()
    power_pressed = pyqtSignal()
    volume_up_pressed = pyqtSignal()
    volume_down_pressed = pyqtSignal()
    rotate_pressed = pyqtSignal()
    lock_screen_pressed = pyqtSignal()
    menu_pressed = pyqtSignal()
    
    def __init__(self, parent=None):
        """
        Initialize Control Panel.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        
        # Navigation buttons
        nav_group = QGroupBox('Navigation')
        nav_layout = QHBoxLayout()
        
        home_btn = QPushButton('Home')
        home_btn.clicked.connect(self.home_pressed.emit)
        nav_layout.addWidget(home_btn)
        
        back_btn = QPushButton('Back')
        back_btn.clicked.connect(self.back_pressed.emit)
        nav_layout.addWidget(back_btn)
        
        recent_btn = QPushButton('Recent')
        recent_btn.clicked.connect(self.recent_apps_pressed.emit)
        nav_layout.addWidget(recent_btn)
        
        menu_btn = QPushButton('Menu')
        menu_btn.clicked.connect(self.menu_pressed.emit)
        nav_layout.addWidget(menu_btn)
        
        nav_group.setLayout(nav_layout)
        layout.addWidget(nav_group)
        
        # Power/Lock buttons
        power_group = QGroupBox('Power')
        power_layout = QHBoxLayout()
        
        power_btn = QPushButton('Power')
        power_btn.clicked.connect(self.power_pressed.emit)
        power_layout.addWidget(power_btn)
        
        lock_btn = QPushButton('Lock Screen')
        lock_btn.clicked.connect(self.lock_screen_pressed.emit)
        power_layout.addWidget(lock_btn)
        
        power_group.setLayout(power_layout)
        layout.addWidget(power_group)
        
        # Volume buttons
        volume_group = QGroupBox('Volume')
        volume_layout = QHBoxLayout()
        
        vol_up_btn = QPushButton('Volume Up')
        vol_up_btn.clicked.connect(self.volume_up_pressed.emit)
        volume_layout.addWidget(vol_up_btn)
        
        vol_down_btn = QPushButton('Volume Down')
        vol_down_btn.clicked.connect(self.volume_down_pressed.emit)
        volume_layout.addWidget(vol_down_btn)
        
        volume_group.setLayout(volume_layout)
        layout.addWidget(volume_group)
        
        # Display buttons
        display_group = QGroupBox('Display')
        display_layout = QHBoxLayout()
        
        rotate_btn = QPushButton('Rotate')
        rotate_btn.clicked.connect(self.rotate_pressed.emit)
        display_layout.addWidget(rotate_btn)
        
        display_group.setLayout(display_layout)
        layout.addWidget(display_group)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def set_enabled(self, enabled: bool):
        """
        Enable/disable all controls.
        
        Args:
            enabled: Whether to enable
        """
        for btn in self.findChildren(QPushButton):
            btn.setEnabled(enabled)
