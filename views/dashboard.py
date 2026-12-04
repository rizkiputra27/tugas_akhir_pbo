import sys
from PyQt5.QtWidgets import (QStackedWidget, QWidget, QFrame, QLabel, QPushButton,
QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon





class DashboardView(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        label = QLabel("Dashboard")
        label.setAlignment(Qt.AlignCenter)

        layout.addWidget(label)