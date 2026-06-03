"""
UI Styles for Android USB Screen Viewer.
Provides dark theme styling for the application.
"""

from PyQt5.QtGui import QFont, QColor


# Colors
PRIMARY_COLOR = '#1f1f1f'
SECONDARY_COLOR = '#2d2d2d'
ACCENT_COLOR = '#4CAF50'
TEXT_COLOR = '#ffffff'
MUTED_TEXT = '#b0b0b0'
ERROR_COLOR = '#f44336'
WARNING_COLOR = '#ff9800'
INFO_COLOR = '#2196F3'

# Fonts
DEFAULT_FONT = QFont('Segoe UI', 10)
TITLE_FONT = QFont('Segoe UI', 12, QFont.Bold)
SMALL_FONT = QFont('Segoe UI', 9)


def get_dark_stylesheet() -> str:
    """
    Get dark theme stylesheet.
    
    Returns:
        CSS stylesheet string
    """
    return f"""
    QMainWindow {{
        background-color: {PRIMARY_COLOR};
        color: {TEXT_COLOR};
    }}
    
    QWidget {{
        background-color: {PRIMARY_COLOR};
        color: {TEXT_COLOR};
    }}
    
    QGroupBox {{
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 4px;
        margin-top: 8px;
        padding-top: 8px;
        color: {TEXT_COLOR};
    }}
    
    QGroupBox::title {{
        subcontrol-origin: margin;
        left: 10px;
        padding: 0 3px 0 3px;
    }}
    
    QPushButton {{
        background-color: {ACCENT_COLOR};
        color: {TEXT_COLOR};
        border: none;
        border-radius: 4px;
        padding: 6px 12px;
        font-weight: bold;
    }}
    
    QPushButton:hover {{
        background-color: #45a049;
    }}
    
    QPushButton:pressed {{
        background-color: #3d8b40;
    }}
    
    QPushButton:disabled {{
        background-color: {SECONDARY_COLOR};
        color: {MUTED_TEXT};
    }}
    
    QPushButton#dangerButton {{
        background-color: {ERROR_COLOR};
    }}
    
    QPushButton#dangerButton:hover {{
        background-color: #da190b;
    }}
    
    QLineEdit {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 4px;
        padding: 6px;
        selection-background-color: {ACCENT_COLOR};
    }}
    
    QLineEdit:focus {{
        border: 1px solid {ACCENT_COLOR};
    }}
    
    QTextEdit {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 4px;
        padding: 4px;
    }}
    
    QTextEdit:focus {{
        border: 1px solid {ACCENT_COLOR};
    }}
    
    QComboBox {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 4px;
        padding: 4px;
    }}
    
    QComboBox::drop-down {{
        border: none;
    }}
    
    QComboBox QAbstractItemView {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        selection-background-color: {ACCENT_COLOR};
    }}
    
    QListWidget {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 4px;
    }}
    
    QListWidget::item:selected {{
        background-color: {ACCENT_COLOR};
    }}
    
    QListWidget::item:hover {{
        background-color: #444444;
    }}
    
    QTabWidget::pane {{
        border: 1px solid {SECONDARY_COLOR};
    }}
    
    QTabBar::tab {{
        background-color: {SECONDARY_COLOR};
        color: {MUTED_TEXT};
        padding: 6px 20px;
        border: 1px solid {SECONDARY_COLOR};
    }}
    
    QTabBar::tab:selected {{
        background-color: {ACCENT_COLOR};
        color: {TEXT_COLOR};
    }}
    
    QLabel {{
        color: {TEXT_COLOR};
    }}
    
    QCheckBox {{
        color: {TEXT_COLOR};
        spacing: 5px;
    }}
    
    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
    }}
    
    QCheckBox::indicator:unchecked {{
        background-color: {SECONDARY_COLOR};
        border: 1px solid {SECONDARY_COLOR};
        border-radius: 3px;
    }}
    
    QCheckBox::indicator:checked {{
        background-color: {ACCENT_COLOR};
        border: 1px solid {ACCENT_COLOR};
        border-radius: 3px;
    }}
    
    QScrollBar:vertical {{
        background-color: {PRIMARY_COLOR};
        width: 12px;
        margin: 0px 0px 0px 0px;
    }}
    
    QScrollBar::handle:vertical {{
        background-color: {SECONDARY_COLOR};
        border-radius: 6px;
        min-height: 20px;
    }}
    
    QScrollBar::handle:vertical:hover {{
        background-color: #555555;
    }}
    
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        border: none;
        background: none;
    }}
    
    QSplitter::handle {{
        background-color: {SECONDARY_COLOR};
    }}
    
    QMenuBar {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
    }}
    
    QMenuBar::item:selected {{
        background-color: {ACCENT_COLOR};
    }}
    
    QMenu {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
    }}
    
    QMenu::item:selected {{
        background-color: {ACCENT_COLOR};
    }}
    
    QStatusBar {{
        background-color: {SECONDARY_COLOR};
        color: {TEXT_COLOR};
        border-top: 1px solid #404040;
    }}
    
    QDialog {{
        background-color: {PRIMARY_COLOR};
        color: {TEXT_COLOR};
    }}
    """


def get_log_stylesheet() -> str:
    """
    Get stylesheet for log display.
    
    Returns:
        CSS stylesheet for logs
    """
    return f"""
    QTextEdit {{
        background-color: {PRIMARY_COLOR};
        color: {TEXT_COLOR};
        font-family: 'Courier New';
        font-size: 9pt;
        border: 1px solid {SECONDARY_COLOR};
    }}
    """
