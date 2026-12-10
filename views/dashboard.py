from PyQt5.QtWidgets import (
    QWidget, QLabel, QFrame, QVBoxLayout,
    QGridLayout, QTableWidget, QHeaderView
)


class DashboardView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(20)

        judul = QLabel("DASHBOARD GUDANG")
        judul.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul)

 