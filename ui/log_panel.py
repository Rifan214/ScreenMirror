"""
Log Panel UI for Android USB Screen Viewer.
Displays real-time logs and events.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTextEdit
from PyQt5.QtCore import pyqtSignal, QTimer
from PyQt5.QtGui import QTextCursor, QColor, QFont
from datetime import datetime
import logging

from core.logger import get_logger

logger = get_logger(__name__)


class LogHandler(logging.Handler):
    """Custom logging handler for Qt text widget."""
    
    def __init__(self, text_widget):
        super().__init__()
        self.text_widget = text_widget
    
    def emit(self, record):
        """Emit log record to text widget."""
        try:
            msg = self.format(record)
            self.text_widget.append_log(msg, record.levelno)
        except Exception:
            self.handleError(record)


class LogPanel(QWidget):
    """Panel for displaying application logs."""
    
    def __init__(self, parent=None):
        """
        Initialize Log Panel.
        
        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.log_messages = []
        self.init_ui()
        self._setup_logging()
    
    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        
        # Log text display
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setFont(QFont('Courier New', 9))
        layout.addWidget(self.log_display)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        clear_btn = QPushButton('Clear Logs')
        clear_btn.clicked.connect(self.clear_logs)
        button_layout.addWidget(clear_btn)
        
        export_btn = QPushButton('Export Logs')
        export_btn.clicked.connect(self.export_logs)
        button_layout.addWidget(export_btn)
        
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def _setup_logging(self):
        """Setup logging handler."""
        try:
            app_logger = logging.getLogger('AndroidUSBViewer')
            handler = LogHandler(self)
            handler.setFormatter(logging.Formatter(
                '%(asctime)s - %(levelname)s - %(name)s - %(message)s',
                datefmt='%H:%M:%S'
            ))
            app_logger.addHandler(handler)
        except Exception as e:
            logger.error(f'Error setting up log handler: {e}')
    
    def append_log(self, message: str, level: int = logging.INFO):
        """
        Append message to log.
        
        Args:
            message: Log message
            level: Log level
        """
        # Color based on level
        if level >= logging.ERROR:
            color = QColor('#f44336')  # Red
        elif level >= logging.WARNING:
            color = QColor('#ff9800')  # Orange
        elif level >= logging.INFO:
            color = QColor('#2196F3')  # Blue
        else:
            color = QColor('#b0b0b0')  # Gray
        
        cursor = self.log_display.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.log_display.setTextCursor(cursor)
        
        # Set color
        char_format = cursor.charFormat()
        char_format.setForeground(color)
        cursor.setCharFormat(char_format)
        
        # Append message
        cursor.insertText(message + '\n')
        
        # Keep log size manageable
        self.log_messages.append(message)
        if len(self.log_messages) > 1000:
            self.log_messages.pop(0)
    
    def clear_logs(self):
        """Clear all logs."""
        self.log_display.clear()
        self.log_messages = []
        logger.info('Logs cleared')
    
    def export_logs(self):
        """Export logs to file."""
        from pathlib import Path
        
        try:
            logs_dir = Path(__file__).parent.parent / 'logs'
            logs_dir.mkdir(parents=True, exist_ok=True)
            
            export_file = logs_dir / f'export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
            
            with open(export_file, 'w', encoding='utf-8') as f:
                for msg in self.log_messages:
                    f.write(msg + '\n')
            
            logger.info(f'Logs exported to: {export_file}')
        except Exception as e:
            logger.error(f'Error exporting logs: {e}')
