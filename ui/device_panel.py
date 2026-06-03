"""
Device Panel UI for Android USB Screen Viewer.
Displays device information and device list.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QListWidgetItem,
    QGroupBox, QLabel, QPushButton
)
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QIcon, QPixmap

from core.adb_manager import DeviceInfo
from core.utils import format_bytes
from . import styles


class DevicePanel(QWidget):
    """Panel displaying connected devices."""
    
    device_selected = pyqtSignal(str)  # device_id
    refresh_requested = pyqtSignal()
    
    def __init__(self, parent=None):
        """
        Initialize Device Panel.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.devices = {}
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        
        # Device list
        list_label = QLabel('Connected Devices:')
        list_label.setFont(styles.TITLE_FONT)
        layout.addWidget(list_label)
        
        self.device_list = QListWidget()
        self.device_list.itemSelectionChanged.connect(self._on_device_selected)
        layout.addWidget(self.device_list)
        
        # Device info panel
        info_group = QGroupBox('Device Information')
        info_layout = QVBoxLayout()
        
        self.model_label = QLabel('Model: -')
        self.brand_label = QLabel('Brand: -')
        self.version_label = QLabel('Android: -')
        self.battery_label = QLabel('Battery: -')
        self.resolution_label = QLabel('Resolution: -')
        self.status_label = QLabel('Status: Disconnected')
        
        info_layout.addWidget(self.model_label)
        info_layout.addWidget(self.brand_label)
        info_layout.addWidget(self.version_label)
        info_layout.addWidget(self.battery_label)
        info_layout.addWidget(self.resolution_label)
        info_layout.addWidget(self.status_label)
        
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        refresh_btn = QPushButton('Refresh')
        refresh_btn.clicked.connect(self.refresh_requested.emit)
        button_layout.addWidget(refresh_btn)
        
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def update_devices(self, devices: dict):
        """
        Update device list.
        
        Args:
            devices: Dictionary of device_id -> DeviceInfo
        """
        self.devices = devices
        self.device_list.clear()
        
        for device_id, info in devices.items():
            item_text = f'{info.model} ({info.brand}) - {device_id}'
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, device_id)
            self.device_list.addItem(item)
    
    def add_device(self, device_id: str, info: DeviceInfo):
        """
        Add device to list.
        
        Args:
            device_id: Device ID
            info: Device information
        """
        self.devices[device_id] = info
        
        # Check if already in list
        for i in range(self.device_list.count()):
            if self.device_list.item(i).data(Qt.UserRole) == device_id:
                return
        
        item_text = f'{info.model} ({info.brand}) - {device_id}'
        item = QListWidgetItem(item_text)
        item.setData(Qt.UserRole, device_id)
        self.device_list.addItem(item)
    
    def remove_device(self, device_id: str):
        """
        Remove device from list.
        
        Args:
            device_id: Device ID
        """
        if device_id in self.devices:
            del self.devices[device_id]
        
        for i in range(self.device_list.count()):
            if self.device_list.item(i).data(Qt.UserRole) == device_id:
                self.device_list.takeItem(i)
                break
    
    def update_device_info(self, device_id: str, info: DeviceInfo):
        """
        Update device information display.
        
        Args:
            device_id: Device ID
            info: Device information
        """
        self.devices[device_id] = info
        
        # Update if this device is selected
        if self.device_list.currentItem():
            if self.device_list.currentItem().data(Qt.UserRole) == device_id:
                self._display_device_info(info)
    
    def _on_device_selected(self):
        """Handle device selection."""
        current_item = self.device_list.currentItem()
        if current_item:
            device_id = current_item.data(Qt.UserRole)
            if device_id in self.devices:
                info = self.devices[device_id]
                self._display_device_info(info)
                self.device_selected.emit(device_id)
    
    def _display_device_info(self, info: DeviceInfo):
        """Display device information."""
        self.model_label.setText(f'Model: {info.model}')
        self.brand_label.setText(f'Brand: {info.brand}')
        self.version_label.setText(f'Android: {info.android_version}')
        self.battery_label.setText(f'Battery: {info.battery}% ({"Charging" if info.charging else "Not charging"})')
        self.resolution_label.setText(f'Resolution: {info.resolution[0]}x{info.resolution[1]}')
        self.status_label.setText(f'Status: Online')
    
    def get_selected_device(self) -> str:
        """
        Get selected device ID.
        
        Returns:
            Device ID or empty string
        """
        current_item = self.device_list.currentItem()
        if current_item:
            return current_item.data(Qt.UserRole)
        return ''
