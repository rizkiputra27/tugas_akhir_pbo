from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt

class MasterBarang(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("Master Barang")
        label.setAlignment(Qt.AlignCenter)

        layout.addWidget(label)