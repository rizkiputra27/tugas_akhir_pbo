from PyQt5.QtCore import Qt, QRegExp
from PyQt5.QtGui import QRegExpValidator
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit, QComboBox,
    QTableWidget, QTableWidgetItem, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView,
    QAbstractItemView
)


class StokView(QWidget):
    def __init__(self):
        super().__init__()
        self.selected_id_stok = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        judul = QLabel("Manajemen Stok")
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

        self.kode_stok = QLineEdit()
        self.kode_stok.setPlaceholderText("Masukkan kode stok (contoh: STK-001)")

        self.nama_stok = QLineEdit()
        self.nama_stok.setPlaceholderText("Masukkan nama stok / barang")

        self.jumlah_stok = QLineEdit()
        self.jumlah_stok.setPlaceholderText("Masukkan jumlah stok (angka)")
        self.jumlah_stok.setValidator(QRegExpValidator(QRegExp(r"[0-9]{0,10}"), self))

        self.satuan = QLineEdit()
        self.satuan.setPlaceholderText("Satuan (contoh: pcs, box, kg)")

        self.harga_beli = QLineEdit()
        self.harga_beli.setPlaceholderText("Masukkan harga beli (angka)")
        self.harga_beli.setValidator(QRegExpValidator(QRegExp(r"[0-9.]{0,18}"), self))

        self.harga_jual = QLineEdit()
        self.harga_jual.setPlaceholderText("Masukkan harga jual (angka)")
        self.harga_jual.setValidator(QRegExpValidator(QRegExp(r"[0-9.]{0,18}"), self))

        self.combo_supplier = QComboBox()
        self.combo_supplier.addItem("-- Tanpa Supplier --", None)

        # Alias agar kompatibel dengan StokController
        self.input_kode_stok = self.kode_stok
        self.input_nama_stok = self.nama_stok
        self.input_jumlah_stok = self.jumlah_stok
        self.input_satuan = self.satuan
        self.input_harga_beli = self.harga_beli
        self.input_harga_jual = self.harga_jual

        input_list = [
            self.kode_stok,
            self.nama_stok,
            self.jumlah_stok,
            self.satuan,
            self.harga_beli,
            self.harga_jual,
            self.combo_supplier,
        ]

        nama_input = [
            "Kode Stok",
            "Nama Stok",
            "Jumlah Stok",
            "Satuan",
            "Harga Beli",
            "Harga Jual",
            "Supplier",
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

        keterangan_tabel = QLabel("Tabel daftar stok")
        keterangan_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)

        layout.addWidget(keterangan_tabel)

        self.tabel = QTableWidget()
        self.tabel.setColumnCount(8)

        self.tabel.setHorizontalHeaderLabels([
            "ID Stok",
            "Kode Stok",
            "Nama Stok",
            "Jumlah",
            "Satuan",
            "Harga Beli",
            "Harga Jual",
            "Supplier",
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

        # Alias tabel agar kompatibel dengan StokController
        self.table_stok = self.tabel

        layout.addWidget(self.tabel)

        self.btn_reset.clicked.connect(self.reset_form)
        self.tabel.cellClicked.connect(self.isi_form_dari_tabel)

    def isi_form_dari_tabel(self, row, _col):
        """Menyimpan id_stok terpilih ke state dan mengisi form dari baris tabel."""
        def _teks(c):
            item = self.tabel.item(row, c)
            return item.text() if item else ""

        id_teks = _teks(0)
        self.selected_id_stok = int(id_teks) if id_teks.isdigit() else None
        self.kode_stok.setText(_teks(1))
        self.nama_stok.setText(_teks(2))
        self.jumlah_stok.setText(_teks(3))
        self.satuan.setText(_teks(4))
        self.harga_beli.setText(_teks(5))
        self.harga_jual.setText(_teks(6))

        item_sup = self.tabel.item(row, 7)
        if item_sup is not None:
            id_sup = item_sup.data(Qt.UserRole)
            idx = self.combo_supplier.findData(id_sup)
            self.combo_supplier.setCurrentIndex(idx if idx >= 0 else 0)

    def reset_form(self):
        self.selected_id_stok = None
        self.kode_stok.clear()
        self.nama_stok.clear()
        self.jumlah_stok.clear()
        self.satuan.clear()
        self.harga_beli.clear()
        self.harga_jual.clear()
        if self.combo_supplier.count() > 0:
            self.combo_supplier.setCurrentIndex(0)
        self.tabel.clearSelection()

    def muat_tabel(self, rows):
        """Mengisi tabel dari list/tuple hasil query stok."""
        self.tabel.setRowCount(0)
        for row_idx, row_data in enumerate(rows):
            self.tabel.insertRow(row_idx)
            for col_idx, val in enumerate(row_data):
                teks = "" if val is None else str(val)
                item = QTableWidgetItem(teks)
                if col_idx in (0, 3):
                    item.setTextAlignment(Qt.AlignCenter)
                self.tabel.setItem(row_idx, col_idx, item)