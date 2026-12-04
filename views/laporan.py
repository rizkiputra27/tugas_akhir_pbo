import sys

from PyQt5.QtWidgets import (
    QApplication, QWidget, QFrame,
    QPushButton, QVBoxLayout,
    QHBoxLayout, QStackedWidget
)

class Laporan(QWidget):
    def __init__(self):
        super().__init__()
        print("Laporan")