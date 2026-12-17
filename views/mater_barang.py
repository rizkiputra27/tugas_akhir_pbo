
from PyQt5.QtWidgets import (
    QWidget, QLabel, QHBoxLayout, QPushButton, QComboBox,
    QVBoxLayout, QFrame, QGridLayout, QLineEdit,
    QTableWidget, QTableWidgetItem, QHeaderView,
    QAbstractItemView
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


class MasterBarang(QWidget):
    def __init__(self):
        super().__init__()

        self.selected_id_barang = None
        self.selected_id_kategori = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        judul = QLabel("Master Barang")
        judul.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul)

        frameInput = QFrame()
        frameInput.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 12px;
            }
        """)

        form = QGridLayout(frameInput)
        form.setContentsMargins(25, 20, 25, 20)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(12)

        # Kode Barang
        self.kode_barang = QLineEdit()
        self.kode_barang.textChanged.connect(lambda text: self.kode_barang.setText(text.upper()))
        self.kode_barang.setPlaceholderText(
            "Masukkan nama barang"
        )
        # Kategori
        self.kategori = QComboBox()
        self.kategori.addItems([
            "Makanan",
            "Minuman",
            "Harian",
            "Alat Mandi",
            "Pakaian",
            "Under 10k",
            "Dapur"
        ])

        # Nama Barang
        self.nama_barang = QLineEdit()
        self.nama_barang.setPlaceholderText(
            "Masukkan nama barang"
        )

        # Satuan
        self.satuan = QComboBox()
        self.satuan.addItems([
            "pcs",
            "Kg",
            "ml",
            "pasang",
            "set"
        ])

        self.gudang = QComboBox()
        self.gudang.setPlaceholderText("Masukkan gudang")

        # Stok
        self.stok = QLineEdit()
        self.stok.setPlaceholderText(
            "Masukkan stok barang"
        )

        # Stok Minimum
        self.stok_min = QLineEdit()
        self.stok_min.setPlaceholderText(
            "Masukkan stok minimum"
        )

        # Daftar Input
        input_list = [
            self.kode_barang,
            self.kategori,
            self.nama_barang,
            self.satuan,
            self.stok_min,
            self.gudang
        ]

        label_input = [
            "Kode Barang",
            "Kategori",
            "Nama",
            "Satuan",
            "Stok Minimum",
            "Gudang"
        ]

        for i in range(len(input_list)):
            label = QLabel(label_input[i])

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

        # Frame QR Code
        qr_frame = QFrame()

        qr_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 12px;
            }
        """)

        qr_layout = QVBoxLayout(qr_frame)
        qr_layout.setContentsMargins(15, 20, 15, 20)
        qr_layout.setSpacing(12)

        # Judul QR
        judul_qr = QLabel("QR Code Barang")
        judul_qr.setAlignment(Qt.AlignCenter)

        judul_qr.setStyleSheet("""
            font-size: 19px;
            font-weight: bold;
            color: #252525;
            border: none;
        """)

        # Preview QR
        self.qr_code = QLabel("Pilih barang")
        self.qr_code.setAlignment(Qt.AlignCenter)
        self.qr_code.setMinimumSize(200, 200)

        self.qr_code.setStyleSheet("""
            QLabel {
                background-color: #FAFAFA;
                border: 1px dashed #BDBDBD;
                border-radius: 8px;
                color: #888888;
                font-size: 15px;
            }
        """)

        # Kode Barang
        self.label_kode_qr = QLabel("Kode: -")
        self.label_kode_qr.setAlignment(Qt.AlignCenter)

        self.label_kode_qr.setStyleSheet("""
            font-size: 15px;
            font-weight: bold;
            color: #1F3F66;
            border: none;
        """)

        qr_layout.addWidget(judul_qr)
        qr_layout.addWidget(self.qr_code, 1)
        qr_layout.addWidget(self.label_kode_qr)

        # Tombol Tambah
        
        # Tombol CRUD
        self.btn_simpan = QPushButton("Tambah")
        self.btn_edit = QPushButton("Edit")
        # self.btn_hapus = QPushButton("Hapus")

        self.btn_simpan.setMinimumSize(120, 50)
        self.btn_edit.setMinimumSize(120, 50)
        # self.btn_hapus.setMinimumSize(120, 50)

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
                background-color: #E5A000;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 17px;
            }
            QPushButton:hover {
                background-color: #C58A00;
            }
        """)

        # self.btn_hapus.setStyleSheet("""
        #     QPushButton {
        #         background-color: #D93636;
        #         color: white;
        #         border: none;
        #         border-radius: 7px;
        #         font-size: 17px;
        #     }
        #     QPushButton:hover {
        #         background-color: #B52B2B;
        #     }
        # """)

        tombol = QHBoxLayout()

        tombol.addWidget(self.btn_simpan)
        tombol.addWidget(self.btn_edit)
        # tombol.addWidget(self.btn_hapus)

        tombol.addStretch()

        form.addLayout(tombol, 6, 0, 1, 2)


        # Container Form dan QR Code
        container_input = QHBoxLayout()
        container_input.setSpacing(18)

        container_input.addWidget(frameInput, 3)
        container_input.addWidget(qr_frame, 1)

        layout.addLayout(container_input)

        # Tabel
        judul_tabel = QLabel("Daftar Barang")

        judul_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)

        layout.addWidget(judul_tabel)

        self.tabel = QTableWidget()
        self.tabel.setColumnCount(5)

        self.tabel.setColumnCount(7)

        self.tabel.setHorizontalHeaderLabels([
            "ID",
            "Kode Barang",
            "Kategori",
            "Nama Barang",
            "Satuan",
            "Stok Minimum",
            "Gudang"
        ])

        self.tabel.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.tabel.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.tabel.setEditTriggers(
            QAbstractItemView.NoEditTriggers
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

        self.tabel.cellClicked.connect(
            self.isi_form_dari_tabel
        )

    # Mengisi Form dari Tabel
    def isi_form_dari_tabel(self, row, _col):

        def _teks(c):
            item = self.tabel.item(row, c)
            return item.text() if item else ""

        id_teks = _teks(0)

        self.selected_id_barang = (
            int(id_teks) if id_teks.isdigit() else None
        )

        self.kode_barang.setText(_teks(1))

        kategori_teks = _teks(2)

        self.selected_id_kategori = kategori_teks or None
        
        self.nama_barang.setText(_teks(3))
        self.satuan.setCurrentText(_teks(4))
        self.stok_min.setText(_teks(5))
        self.gudang.setCurrentText(_teks(6))

        # Mengambil gambar QR dari tabel
        item_id = self.tabel.item(row, 0)

        gambar_qr = item_id.data(Qt.UserRole)

        kode_barang = _teks(1)

        # Menampilkan QR Code
        self.tampilkan_qrcode(
            gambar_qr,
            kode_barang
        )

    # Mengisi Tabel dari Database
    
    def muat_tabel(self, rows):

        self.tabel.setRowCount(0)

        if not rows:
            return

        for row_idx, row_data in enumerate(rows):

            self.tabel.insertRow(row_idx)

            data = [
                row_data.get("id_barang"),
                row_data.get("kode_barang"),
                row_data.get("id_kategori"),
                row_data.get("nama_barang"),
                row_data.get("satuan"),
                row_data.get("stok_minimum"),
                row_data.get("gudang")
            ]

            for col_idx, val in enumerate(data):

                teks = "" if val is None else str(val)

                item = QTableWidgetItem(teks)

                if col_idx == 0:

                    item.setTextAlignment(Qt.AlignCenter)

                    # Simpan gambar QR Code
                    item.setData(
                        Qt.UserRole,
                        row_data.get("qr_code")
                    )

                self.tabel.setItem(row_idx, col_idx, item)

    def tampilkan_qrcode(self, gambar_qr, kode_barang):
        if gambar_qr:

            pixmap = QPixmap()

            pixmap.loadFromData(bytes(gambar_qr))

            self.qr_code.setPixmap(
                pixmap.scaled(
                    180,
                    180,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )

            self.label_kode_qr.setText(
                f"Kode: {kode_barang}"
            )

        else:

            self.qr_code.clear()
            self.qr_code.setText("QR Code tidak tersedia")

            self.label_kode_qr.setText("Kode: -")
