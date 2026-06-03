"""
Android USB Screen Viewer
Main entry point for the application.
"""

import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from ui.main_window import MainWindow
from core.logger import ApplicationLogger


def main():
    """Main entry point."""
    # Initialize logger
    logger_instance = ApplicationLogger()
    
    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName('Android USB Screen Viewer')
    app.setApplicationVersion('1.0.0')
    
    # Create main window
    window = MainWindow()
    window.show()
    
    # Run application
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
