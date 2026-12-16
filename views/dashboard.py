from PyQt5.QtWidgets import (
    QWidget, QLabel, QFrame, QVBoxLayout,
    QGridLayout, QTableWidget, QHeaderView
)


class DashboardView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(18)

        # Judul
        judul = QLabel("DASHBOARD INVENTARIS")
        judul.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul)

        # Kartu informasi
        kartu_layout = QGridLayout()
        kartu_layout.setSpacing(15)

        self.kartu_barang, self.nilai_barang = self.buat_kartu("Total Barang")
        self.kartu_stok, self.nilai_stok = self.buat_kartu("Total Stok")
        self.kartu_menipis, self.nilai_menipis = self.buat_kartu("Stok Menipis")
        self.kartu_gudang, self.nilai_gudang = self.buat_kartu("Total Gudang")

        kartu_layout.addWidget(self.kartu_barang, 0, 0)
        kartu_layout.addWidget(self.kartu_stok, 0, 1)
        kartu_layout.addWidget(self.kartu_menipis, 0, 2)
        kartu_layout.addWidget(self.kartu_gudang, 0, 3)

        layout.addLayout(kartu_layout)

        # Judul tabel
        judul_tabel = QLabel("Informasi Stok Barang Menipis")
        judul_tabel.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul_tabel)

        # Tabel stok
        self.tabel_stok = QTableWidget()
        self.tabel_stok.setColumnCount(5)

        self.tabel_stok.setHorizontalHeaderLabels([
            "Nama Barang",
            "Stok",
            "Satuan",
            "Stok Minimum",
            "Status"
        ])

        self.tabel_stok.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel_stok.setAlternatingRowColors(True)
        self.tabel_stok.setMinimumHeight(250)

        self.tabel_stok.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #EAF1F8;
                gridline-color: #D0D0D0;
                font-size: 14px;
            }

            QHeaderView::section {
                background-color: #1F3F66;
                color: white;
                padding: 10px;
                font-weight: bold;
                border: none;
            }
        """)

        layout.addWidget(self.tabel_stok)

        layout.addStretch()

    # Fungsi membuat kartu
    def buat_kartu(self, nama):

        kartu = QFrame()
        kartu.setMinimumHeight(120)

        kartu.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 10px;
            }
        """)

        isi = QVBoxLayout(kartu)

        label_nama = QLabel(nama)
        label_nama.setStyleSheet("""
            font-size: 16px;
            color: #555555;
            border: none;
        """)

        label_jumlah = QLabel("0")
        label_jumlah.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #006994;
            border: none;
        """)

        isi.addWidget(label_nama)
        isi.addWidget(label_jumlah)

        return kartu, label_jumlah