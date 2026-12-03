import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class DashboardView(QWidget):
    def __init__(self,username,role):
        super().__init__()

        self.setWindowTitle("Aplikasi Inventaris Barang")
        self.showMaximized()

        # Layout utama
        layout = QHBoxLayout()
        self.setLayout(layout)

        # Sidebar
        sidebar = QVBoxLayout()

        judul = QLabel("INVENTARIS BARANG")
        judul.setStyleSheet("font-size: 18px; font-weight: bold;")
        sidebar.addWidget(judul)