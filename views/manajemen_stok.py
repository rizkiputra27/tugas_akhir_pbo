from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QTableWidget,
    QHeaderView,
)
from PyQt5.QtGui import QFont, QIcon


class StokView(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowIcon(QIcon("assets/logo window.png"))
        self.setWindowTitle("Manajemen Stok - StokPy")
        self.resize(920, 560)

        self.fontStyle_judul = QFont("Inter", 14)
        self.fontStyle_judul.setBold(True)

        self.fontStyle_form_label = QFont("Inter", 8)
        self.fontStyle_form_label.setBold(True)

        # Judul Halaman
        self.label_judul = QLabel("Manajemen Stok Barang", self)
        self.label_judul.setFont(self.fontStyle_judul)
        self.label_judul.move(25, 15)
        self.label_judul.resize(350, 30)

        # Form Input - Nama Barang
        self.label_nama_barang = QLabel("Nama Barang", self)
        self.label_nama_barang.setFont(self.fontStyle_form_label)
        self.label_nama_barang.move(25, 60)

        self.input_nama_barang = QLineEdit(self)
        self.input_nama_barang.setPlaceholderText("Contoh: Buku Tulis")
        self.input_nama_barang.setFixedWidth(210)
        self.input_nama_barang.move(25, 80)

        # Form Input - Kategori
        self.label_kategori = QLabel("Kategori", self)
        self.label_kategori.setFont(self.fontStyle_form_label)
        self.label_kategori.move(255, 60)

        self.combo_kategori = QComboBox(self)
        self.combo_kategori.setFixedWidth(180)
        self.combo_kategori.move(255, 80)

        # Form Input - Stok Minimum
        self.label_stok_minimum = QLabel("Stok Minimum", self)
        self.label_stok_minimum.setFont(self.fontStyle_form_label)
        self.label_stok_minimum.move(455, 60)

        self.input_stok_minimum = QLineEdit(self)
        self.input_stok_minimum.setPlaceholderText("Contoh: 5")
        self.input_stok_minimum.setFixedWidth(140)
        self.input_stok_minimum.move(455, 80)

        # Form Input - Stok
        self.label_stok = QLabel("Jumlah Stok", self)
        self.label_stok.setFont(self.fontStyle_form_label)
        self.label_stok.move(25, 115)

        self.input_stok = QLineEdit(self)
        self.input_stok.setPlaceholderText("Contoh: 50")
        self.input_stok.setFixedWidth(120)
        self.input_stok.move(25, 135)

        # Form Input - Satuan
        self.label_satuan = QLabel("Satuan", self)
        self.label_satuan.setFont(self.fontStyle_form_label)
        self.label_satuan.move(165, 115)

        self.input_satuan = QLineEdit(self)
        self.input_satuan.setPlaceholderText("Contoh: pcs / box")
        self.input_satuan.setFixedWidth(120)
        self.input_satuan.move(165, 135)

        # Tombol Aksi CRUD
        self.btn_tambah = QPushButton("Tambah Barang", self)
        self.btn_tambah.move(310, 134)
        self.btn_tambah.resize(120, 26)

        self.btn_ubah_stok = QPushButton("Ubah Stok", self)
        self.btn_ubah_stok.move(440, 134)
        self.btn_ubah_stok.resize(110, 26)

        self.btn_hapus = QPushButton("Hapus", self)
        self.btn_hapus.move(560, 134)
        self.btn_hapus.resize(100, 26)

        self.btn_refresh = QPushButton("Refresh", self)
        self.btn_refresh.move(670, 134)
        self.btn_refresh.resize(100, 26)

        # Tabel Data Stok
        self.tabel_stok = QTableWidget(self)
        self.tabel_stok.move(25, 180)
        self.tabel_stok.resize(870, 350)
        self.tabel_stok.setColumnCount(6)
        self.tabel_stok.setHorizontalHeaderLabels([
            "ID",
            "Nama Barang",
            "Stok",
            "Satuan",
            "Kategori",
            "Stok Minimum",
        ])
        self.tabel_stok.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabel_stok.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabel_stok.setEditTriggers(QTableWidget.NoEditTriggers)

        self.muat_pilihan_awal()

    def muat_pilihan_awal(self):
        self.combo_kategori.clear()
        self.combo_kategori.addItem("-- Pilih Kategori --", None)
        self.combo_kategori.addItem("Umum", 1)