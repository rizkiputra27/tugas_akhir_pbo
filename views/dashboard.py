import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class DashboardView(QWidget):
    def __init__(self,username,role):
        super().__init__()

        self.setWindowTitle("Aplikasi Inventaris Barang")
        self.setGeometry(100, 100, 1000, 600)

        # Layout utama
        layout = QHBoxLayout()
        self.setLayout(layout)

        # Sidebar   
        sidebar = QVBoxLayout()

        judul = QLabel("INVENTARIS BARANG")
        judul.setStyleSheet("font-size: 18px; font-weight: bold;")
        sidebar.addWidget(judul)

        # Tombol menu
        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_barang = QPushButton("Data Barang")
        self.btn_kategori = QPushButton("Kategori")
        self.btn_masuk = QPushButton("Barang Masuk")
        self.btn_keluar = QPushButton("Barang Keluar")
        self.btn_laporan = QPushButton("Laporan")

        sidebar.addWidget(self.btn_dashboard)
        sidebar.addWidget(self.btn_barang)
        sidebar.addWidget(self.btn_kategori)
        sidebar.addWidget(self.btn_masuk)
        sidebar.addWidget(self.btn_keluar)
        sidebar.addWidget(self.btn_laporan)

        sidebar.addStretch()

        # QStackedWidget
        self.stackedWidget = QStackedWidget()

        # Membuat halaman
        self.halaman_dashboard()
        self.halaman_barang()
        self.halaman_kategori()
        self.halaman_masuk()
        self.halaman_keluar()
        self.halaman_laporan()

        # Mengatur layout
        layout.addLayout(sidebar, 1)
        layout.addWidget(self.stackedWidget, 4)

        # Menghubungkan tombol dengan halaman
        self.btn_dashboard.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(0)
        )

        self.btn_barang.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(1)
        )

        self.btn_kategori.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(2)
        )

        self.btn_masuk.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(3)
        )

        self.btn_keluar.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(4)
        )

        self.btn_laporan.clicked.connect(
            lambda: self.stackedWidget.setCurrentIndex(5)
        )

        # Tampilan awal
        self.stackedWidget.setCurrentIndex(0)

        # CSS
        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                font-size: 14px;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QLabel {
                color: #222222;
            }
        """)

    # HALAMAN DASHBOARD
    def halaman_dashboard(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Dashboard")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        layout.addWidget(judul)

        layout.addWidget(QLabel("Selamat Datang di Aplikasi Inventaris Barang"))

        layout.addWidget(QLabel("Total Barang       : 100"))
        layout.addWidget(QLabel("Total Kategori     : 5"))
        layout.addWidget(QLabel("Barang Masuk       : 25"))
        layout.addWidget(QLabel("Barang Keluar      : 15"))

        layout.addStretch()

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)

    # HALAMAN DATA BARANG
    def halaman_barang(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Data Barang")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        tabel = QTableWidget(3, 4)
        tabel.setHorizontalHeaderLabels(
            ["Kode", "Nama Barang", "Kategori", "Stok"]
        )

        data = [
            ["B001", "Laptop", "Elektronik", "10"],
            ["B002", "Mouse", "Aksesoris", "20"],
            ["B003", "Keyboard", "Aksesoris", "15"]
        ]

        for baris in range(len(data)):
            for kolom in range(len(data[baris])):
                tabel.setItem(
                    baris, kolom,
                    QTableWidgetItem(data[baris][kolom])
                )

        layout.addWidget(judul)
        layout.addWidget(tabel)

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)

    # HALAMAN KATEGORI
    def halaman_kategori(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Kategori Barang")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        layout.addWidget(judul)
        layout.addWidget(QLabel("Halaman Data Kategori"))

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)

    # HALAMAN BARANG MASUK
    def halaman_masuk(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Barang Masuk")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        layout.addWidget(judul)
        layout.addWidget(QLabel("Halaman Pencatatan Barang Masuk"))

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)

    # HALAMAN BARANG KELUAR
    def halaman_keluar(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Barang Keluar")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        layout.addWidget(judul)
        layout.addWidget(QLabel("Halaman Pencatatan Barang Keluar"))

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)

    # HALAMAN LAPORAN
    def halaman_laporan(self):
        halaman = QWidget()
        layout = QVBoxLayout()

        judul = QLabel("Laporan Inventaris")
        judul.setStyleSheet("font-size: 24px; font-weight: bold;")

        layout.addWidget(judul)
        layout.addWidget(QLabel("Halaman Laporan Inventaris Barang"))

        halaman.setLayout(layout)
        self.stackedWidget.addWidget(halaman)