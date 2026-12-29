from PySide6.QtWidgets import QApplication, QLabel
import sys
# from gui.main_window_v3 import MainWindow
# from gui.main_window import MainWindow
# from gui.main_windows_v2 import MainWindow
from gui.main_window_v4 import MainWindow
import sys
import os


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())