"""
Toolbar UI for Android USB Screen Viewer.
Provides quick access toolbar.
"""

from PyQt5.QtWidgets import (
    QToolBar, QPushButton, QLineEdit, QComboBox, QLabel, QSpinBox, QWidget, QSizePolicy
)
from PyQt5.QtCore import pyqtSignal, Qt


class Toolbar(QToolBar):
    """Toolbar with quick access buttons."""
    
    # Signals
    connect_wireless = pyqtSignal(str)  # ip_address
    disconnect_wireless = pyqtSignal()
    check_adb = pyqtSignal()
    check_scrcpy = pyqtSignal()
    
    def __init__(self, parent=None):
        """
        Initialize Toolbar.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.setMovable(False)
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI components."""
        # Check buttons
        check_adb_btn = QPushButton('Check ADB')
        check_adb_btn.clicked.connect(self.check_adb.emit)
        self.addWidget(check_adb_btn)
        
        check_scrcpy_btn = QPushButton('Check scrcpy')
        check_scrcpy_btn.clicked.connect(self.check_scrcpy.emit)
        self.addWidget(check_scrcpy_btn)
        
        self.addSeparator()
        
        # Wireless connection
        self.addWidget(QLabel('Wireless IP:'))
        self.ip_input = QLineEdit()
        self.ip_input.setPlaceholderText('192.168.1.100')
        self.ip_input.setMaximumWidth(150)
        self.addWidget(self.ip_input)
        
        connect_wireless_btn = QPushButton('Connect')
        connect_wireless_btn.clicked.connect(self._on_connect_wireless)
        self.addWidget(connect_wireless_btn)
        
        disconnect_wireless_btn = QPushButton('Disconnect')
        disconnect_wireless_btn.clicked.connect(self.disconnect_wireless.emit)
        self.addWidget(disconnect_wireless_btn)
        
        # Add stretch spacer
        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.addWidget(spacer)
    
    def _on_connect_wireless(self):
        """Handle wireless connection."""
        ip = self.ip_input.text().strip()
        if ip:
            self.connect_wireless.emit(ip)
