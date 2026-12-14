from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTableWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView,
    QCompleter
)
from PyQt5.QtCore import Qt
from datetime import datetime


class StokOut(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        # Judul
        judul = QLabel("STOK OUT")
        judul.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #1F3F66;
        """)

        layout.addWidget(judul)

        # Card Form
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 10px;
            }
        """)

        form = QGridLayout(card)
        form.setContentsMargins(25, 20, 25, 20)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(12)

        # Tanggal
        self.tanggal = QLineEdit()
        self.tanggal.setText(datetime.now().strftime("%Y-%m-%d"))
        self.tanggal.setReadOnly(True)
        
        # Barang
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

        # Gudang
        self.gudang = QComboBox()
        self.gudang.setEditable(True)  # Mengizinkan ketik manual
        self.gudang.setInsertPolicy(QComboBox.NoInsert)
        self.gudang.lineEdit().setPlaceholderText("Pilih atau ketik nama gudang")

        completer_gudang = QCompleter(self.gudang.model(), self.gudang)
        completer_gudang.setCaseSensitivity(Qt.CaseInsensitive)  # Tidak peduli huruf besar/kecil
        completer_gudang.setFilterMode(Qt.MatchContains)         # Mencari kecocokan di tengah/awal kata
        completer_gudang.setCompletionMode(QCompleter.PopupCompletion) # Munculkan popup daftar pilihan
        self.gudang.setCompleter(completer_gudang)

        # Jumlah
        self.jumlah = QLineEdit()
        self.jumlah.setPlaceholderText("Masukkan jumlah")

        # Tujuan
        self.tujuan = QLineEdit()
        self.tujuan.setPlaceholderText("Masukkan tujuan")

        # Keterangan
        self.keterangan = QLineEdit()
        self.keterangan.setPlaceholderText("Masukkan keterangan")

        input_list = [
            ("Tanggal", self.tanggal),
            ("Barang", self.barang),
            ("Gudang", self.gudang),
            ("Jumlah", self.jumlah),
            ("Tujuan", self.tujuan),
            ("Keterangan", self.keterangan)
        ]

        for i, (nama, widget) in enumerate(input_list):
            label = QLabel(nama)
            label.setStyleSheet("""
                font-size: 15px;
                color: #444444;
                border: none;
            """)

            widget.setMinimumHeight(40)
            widget.setStyleSheet("""
                QLineEdit, QComboBox {
                    background-color: #FAFAFA;
                    border: 1px solid #BDBDBD;
                    border-radius: 5px;
                    padding: 7px;
                    font-size: 14px;
                }

                QLineEdit:focus, QComboBox:focus {
                    border: 1px solid #006994;
                }
            """)

            form.addWidget(label, i, 0)
            form.addWidget(widget, i, 1)

        layout.addWidget(card)

        # Tombol
        tombol_layout = QHBoxLayout()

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

        # Judul tabel
        judul_tabel = QLabel("Riwayat Barang Keluar")
        judul_tabel.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #1F3F66;
        """)

        layout.addWidget(judul_tabel)

        # Tabel
        self.tabel = QTableWidget()
        self.tabel.setColumnCount(6)

        self.tabel.setHorizontalHeaderLabels([
            "Tanggal",
            "Barang",
            "User",
            "Jumlah",
            "Tujuan",
            "Keterangan"
        ])

        self.tabel.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.tabel.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #D0D0D0;
                gridline-color: #E0E0E0;
                font-size: 13px;
            }

            QHeaderView::section {
                background-color: #1F3F66;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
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

    def reset_form(self):
        self.tanggal.clear()
        self.barang.setCurrentIndex(0)
        self.gudang.setCurrentIndex(0)
        self.jumlah.clear()
        self.tujuan.clear()
        self.keterangan.clear()