from PyQt5.QtCore import Qt, QRegExp
from PyQt5.QtGui import QRegExpValidator
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QTableWidget, QTableWidgetItem, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView,
    QAbstractItemView
)


class ManajemenSup(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_id_supplier = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        judul = QLabel("Manajemen Supplier")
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

        self.nama_supplier = QLineEdit()
        self.nama_supplier.setPlaceholderText("Masukkan nama supplier")

        self.no_telp = QLineEdit()
        self.no_telp.setPlaceholderText("Masukkan nomor telepon supplier (opsional)")
        self.no_telp.setValidator(QRegExpValidator(QRegExp(r"[0-9]{0,20}"), self))

        self.alamat = QLineEdit()
        self.alamat.setPlaceholderText("Masukkan alamat supplier")

        # Alias agar tetap kompatibel jika controller memakai nama lama
        self.input_nama_supplier = self.nama_supplier

        input_list = [
            self.nama_supplier,
            self.no_telp,
            self.alamat
        ]

        nama_input = [
            "Nama Supplier",
            "No. Telp",
            "Alamat"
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
        self.btn_edit = QPushButton("Edit")
        self.btn_hapus = QPushButton("Hapus")
        self.btn_reset = QPushButton("Reset")

        # Alias tombol agar controller yang memanggil btn_tambah tetap jalan
        self.btn_tambah = self.btn_simpan

        for btn in (self.btn_simpan, self.btn_edit, self.btn_hapus, self.btn_reset):
            btn.setMinimumSize(175, 50)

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

        self.btn_edit.setStyleSheet("""
            QPushButton {
                background-color: #1F3F66;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 17px;
            }

            QPushButton:hover {
                background-color: #315B88;
            }
        """)

        self.btn_hapus.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #A61C1C;
                border: 1px solid #A61C1C;
                border-radius: 7px;
                font-size: 17px;
            }

            QPushButton:hover {
                background-color: #FDECEC;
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
        tombol.addWidget(self.btn_edit)
        tombol.addWidget(self.btn_hapus)
        tombol.addWidget(self.btn_reset)
        tombol.addStretch()

        form.addLayout(tombol, len(input_list), 0, 1, 2)

        layout.addWidget(card)

        keterangan_tabel = QLabel("Tabel daftar supplier")
        keterangan_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)

        layout.addWidget(keterangan_tabel)

        self.tabel = QTableWidget()
        self.tabel.setColumnCount(4)

        self.tabel.setHorizontalHeaderLabels([
            "ID Supplier",
            "Nama Supplier",
            "No. Telp",
            "Alamat"
        ])

        self.tabel.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tabel.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tabel.setEditTriggers(QAbstractItemView.NoEditTriggers)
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

        # Alias tabel bila controller memanggil table_supplier
        self.table_supplier = self.tabel

        layout.addWidget(self.tabel)

        self.btn_reset.clicked.connect(self.reset_form)
        self.tabel.cellClicked.connect(self.isi_form_dari_tabel)

    def isi_form_dari_tabel(self, row, _col):
        """Menyimpan id_supplier terpilih ke state dan mengisi form dari baris tabel."""
        def _teks(c):
            item = self.tabel.item(row, c)
            return item.text() if item else ""

        id_teks = _teks(0)
        self.selected_id_supplier = int(id_teks) if id_teks.isdigit() else None
        self.nama_supplier.setText(_teks(1))
        self.no_telp.setText(_teks(2))
        self.alamat.setText(_teks(3))

    def reset_form(self):
        self.selected_id_supplier = None
        self.nama_supplier.clear()
        self.no_telp.clear()
        self.alamat.clear()

    def muat_tabel(self, rows):
        """Mengisi tabel dari list/tuple hasil query SELECT id_supplier, nama_supplier, no_telp, alamat FROM supplier."""
        self.tabel.setRowCount(0)
        for row_idx, row_data in enumerate(rows):
            self.tabel.insertRow(row_idx)
            for col_idx, val in enumerate(row_data):
                teks = "" if val is None else str(val)
                item = QTableWidgetItem(teks)
                if col_idx == 0:
                    item.setTextAlignment(Qt.AlignCenter)
                self.tabel.setItem(row_idx, col_idx, item)