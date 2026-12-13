from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTableWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView,
    QCompleter
)
from PyQt5.QtCore import Qt
from datetime import datetime



class StokIn(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        judul = QLabel("Stok IN")
        judul.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul)

        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 12px;
            }
        """)

        form = QGridLayout(card)
        form.setContentsMargins(25, 20, 25, 20)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(12)

        self.tanggal = QLineEdit()
        self.tanggal.setText(datetime.now().strftime("%Y-%m-%d"))
        self.tanggal.setReadOnly(True)

        self.barang = QComboBox()
        self.barang.setEditable(True)  # Mengizinkan ketik manual
        self.barang.setInsertPolicy(QComboBox.NoInsert)
        self.barang.lineEdit().setPlaceholderText("Pilih atau ketik nama barang")

        # Mengaktifkan saran otomatis (Auto-Complete) saat mengetik
        completer_barang = QCompleter(self.barang.model(), self.barang)
        completer_barang.setCaseSensitivity(Qt.CaseInsensitive)  # Tidak peduli huruf besar/kecil
        completer_barang.setFilterMode(Qt.MatchContains)         # Mencari kecocokan di tengah/awal kata
        completer_barang.setCompletionMode(QCompleter.PopupCompletion) # Munculkan popup daftar pilihan
        self.barang.setCompleter(completer_barang)

        self.supplier = QComboBox()
        self.supplier.setEditable(True)  # Mengizinkan ketik manual
        self.supplier.setInsertPolicy(QComboBox.NoInsert)
        self.supplier.lineEdit().setPlaceholderText("Pilih atau ketik nama supplier")

        completer_supplier = QCompleter(self.supplier.model(), self.supplier)
        completer_supplier.setCaseSensitivity(Qt.CaseInsensitive)  # Tidak peduli huruf besar/kecil
        completer_supplier.setFilterMode(Qt.MatchContains)         # Mencari kecocokan di tengah/awal kata
        completer_supplier.setCompletionMode(QCompleter.PopupCompletion) # Munculkan popup daftar pilihan
        self.supplier.setCompleter(completer_supplier)

        self.gudang = QComboBox()
        self.gudang.setEditable(True)  # Mengizinkan ketik manual
        self.gudang.setInsertPolicy(QComboBox.NoInsert)
        self.gudang.lineEdit().setPlaceholderText("Pilih atau ketik nama gudang")

        completer_gudang = QCompleter(self.gudang.model(), self.gudang)
        completer_gudang.setCaseSensitivity(Qt.CaseInsensitive)  # Tidak peduli huruf besar/kecil
        completer_gudang.setFilterMode(Qt.MatchContains)         # Mencari kecocokan di tengah/awal kata
        completer_gudang.setCompletionMode(QCompleter.PopupCompletion) # Munculkan popup daftar pilihan
        self.gudang.setCompleter(completer_gudang)

        self.jumlah = QLineEdit()
        self.jumlah.setPlaceholderText("Masukkan jumlah barang yang masuk")

        self.keterangan = QLineEdit()
        self.keterangan.setPlaceholderText("Tulisakan keterangan")

        input_list = [
            self.tanggal,
            self.barang,
            self.supplier,
            self.gudang,
            self.jumlah,
            self.keterangan
        ]

        nama_input = [
            "Tanggal",
            "Barang",
            "Supplier",
            "Gudang",
            "Jumlah",
            "Keterangan"
        ]

        # Membuat form
        for i in range(len(input_list)):

            label = QLabel(nama_input[i])
            label.setStyleSheet("""
                font-size: 17px;
                color: #444444;
            """)

            input_list[i].setMinimumHeight(42)

            input_list[i].setStyleSheet("""
                QLineEdit, QComboBox {
                    background-color: #FAFAFA;
                    border: 1px solid #BDBDBD;
                    padding: 7px;
                    font-size: 15px;
                    border-radius: 3px;
                }
            """)

            form.addWidget(label, i, 0)
            form.addWidget(input_list[i], i, 1)

        form.setColumnStretch(1, 1)

        # Tombol
        self.btn_simpan = QPushButton("Simpan")
        self.btn_reset = QPushButton("Reset")

        self.btn_simpan.setMinimumSize(175, 50)
        self.btn_reset.setMinimumSize(175, 50)

        self.btn_simpan.setStyleSheet("""
            QPushButton {
                background-color: #006994;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 17px;
            }

            QPushButton:hover {
                background-color: #315B88;
            }
        """)

        self.btn_reset.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #1F3F66;
                border: 1px solid #1F3F66;
                border-radius: 7px;
                font-size: 17px;
            }

            QPushButton:hover {
                background-color: #EAF1F8;
            }
        """)

        tombol = QHBoxLayout()
        tombol.addWidget(self.btn_simpan)
        tombol.addWidget(self.btn_reset)
        tombol.addStretch()

        form.addLayout(tombol, 7, 0, 1, 2)

        layout.addWidget(card)

        keterangan_tabel = QLabel("Tabel riwayat barang masuk")
        keterangan_tabel.setStyleSheet("""
                    color: #888888;
                    font-size: 20px;
                    """)

        layout.addWidget(keterangan_tabel)
        self.tabel = QTableWidget()
        self.tabel.setColumnCount(7)

        self.tabel.setHorizontalHeaderLabels([
            "ID Masuk",
            "Supplier",
            "User",
            "Tanggal",
            "Nama Barang",
            "Keterangan",
            "Jumlah"
        ])

        self.tabel.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel.setAlternatingRowColors(True)
        self.tabel.setMinimumHeight(175)

        self.tabel.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #EAF1F8;
                gridline-color: #C7CDD4;
                font-size: 14px;
            }

            QHeaderView::section {
                background-color: #1F3F66;
                color: white;
                padding: 10px;
                font-size: 15px;
                font-weight: bold;
                border: none;
            }
        """)

        layout.addWidget(self.tabel)


    def muat_tabel(self,rows):
        self.tabel.setRowCount(0)

        if not rows:
            return

        for row_idx, row_data in enumerate(rows):
            self.tabel.insertRow(row_idx)

            data = [
                row_data.get("")
            ]