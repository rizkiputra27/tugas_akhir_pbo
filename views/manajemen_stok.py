from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QTableWidget, QTableWidgetItem, QVBoxLayout,
    QHBoxLayout, QFrame, QHeaderView, QAbstractItemView
)
from PyQt5.QtGui import QPixmap

class StokView(QWidget):
    """Tampilan tabel barang dengan pencarian."""

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        # Judul halaman
        judul = QLabel("Manajemen Stok")
        judul.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: #252525;
        """)
        layout.addWidget(judul)

        # Panel pencarian
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 12px;
            }
        """)

        search_layout = QHBoxLayout(card)
        search_layout.setContentsMargins(20, 15, 20, 15)
        search_layout.setSpacing(12)

        self.input_cari = QLineEdit()
        self.input_cari.setPlaceholderText(
            "Cari barang (nama, gudang, satuan, kategori, stok)..."
        )
        self.input_cari.setMinimumHeight(42)
        self.input_cari.setStyleSheet("""
            QLineEdit {
                background-color: #FAFAFA;
                border: 1px solid #BDBDBD;
                padding: 7px 12px;
                font-size: 15px;
                border-radius: 5px;
            }
        """)

        self.btn_cari = QPushButton("Cari")
        self.btn_cari.setMinimumSize(130, 42)
        self.btn_cari.setStyleSheet("""
            QPushButton {
                background-color: #006994;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #315B88;
            }
        """)

        search_layout.addWidget(self.input_cari)
        search_layout.addWidget(self.btn_cari)
        layout.addWidget(card)

        # Keterangan tabel
        keterangan_tabel = QLabel("Tabel daftar barang")
        keterangan_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)
        layout.addWidget(keterangan_tabel)

        # Tabel barang
        self.tabel = QTableWidget()
        self.tabel.setColumnCount(8)

        self.tabel.setHorizontalHeaderLabels([
            "ID Barang",
            "Kode Barang",
            "ID Kategori",
            "Nama Barang",
            "Gudang",
            "Satuan",
            "Stok",
            "Stok Minimum"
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
        self.tabel.setMinimumHeight(220)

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

        
        # Container tabel dan QR Code
        container_tabel = QHBoxLayout()
        container_tabel.setSpacing(15)

        # Tabel
        self.table_stok = self.tabel
        container_tabel.addWidget(self.tabel, 4)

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

        # Judul
        judul_qr = QLabel("QR Code Barang")
        judul_qr.setAlignment(Qt.AlignCenter)

        judul_qr.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #252525;
            border: none;
        """)

        # Preview QR
        self.qr_code = QLabel("Cari atau pilih barang")
        self.qr_code.setAlignment(Qt.AlignCenter)
        self.qr_code.setMinimumSize(190, 190)

        self.qr_code.setStyleSheet("""
            QLabel {
                background-color: #FAFAFA;
                border: 1px dashed #BDBDBD;
                border-radius: 8px;
                color: #888888;
                font-size: 14px;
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

        container_tabel.addWidget(qr_frame, 1)

        layout.addLayout(container_tabel)

        # Ketika baris tabel dipilih, tampilkan QR
        self.tabel.cellClicked.connect(
            self.tampilkan_qr_dari_tabel
        )


    def muat_tabel(self, rows):
        """Mengisi tabel berdasarkan data barang dari database."""

        kolom_urutan = [
            "id_barang",
            "kode_barang",
            "id_kategori",
            "nama_barang",
            "nama_gudang",
            "satuan",
            "stok",
            "stok_minimum",
        ]

        self.tabel.blockSignals(True)

        try:
            self.tabel.setRowCount(0)

            if not rows:
                return

            for row_data in rows:

                if isinstance(row_data, dict):
                    nilai_baris = [
                        row_data.get(col, "")
                        for col in kolom_urutan
                    ]

                elif isinstance(row_data, (list, tuple)):
                    nilai_baris = list(
                        row_data[:len(kolom_urutan)]
                    )

                else:
                    continue

                row_idx = self.tabel.rowCount()
                self.tabel.insertRow(row_idx)

                for col_idx, val in enumerate(nilai_baris):

                    teks = "" if val is None else str(val)

                    item = QTableWidgetItem(teks)

                    if col_idx in (0, 1, 2, 6, 7):
                        item.setTextAlignment(Qt.AlignCenter)

                    if col_idx == 1:
                        item.setData(
                            Qt.UserRole,
                            row_data.get("qr_code")
    )

                    self.tabel.setItem(
                        row_idx,
                        col_idx,
                        item
                    )

        finally:
            self.tabel.blockSignals(False)

        # Otomatis menampilkan QR Code hasil pertama
        if self.tabel.rowCount() > 0:

            self.tabel.selectRow(0)

            self.tampilkan_qr_dari_tabel(0, 1)

        else:

            self.tampilkan_qrcode(None, None)

    
    # Menampilkan QR Code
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
            self.qr_code.setText(
                "QR Code tidak tersedia"
            )

            self.label_kode_qr.setText("Kode: -")


    # Mengambil QR Code berdasarkan baris tabel
    def tampilkan_qr_dari_tabel(self, row, col):

        item_kode = self.tabel.item(row, 1)

        if item_kode is None:
            return

        kode_barang = item_kode.text()
        gambar_qr = item_kode.data(Qt.UserRole)

        self.tampilkan_qrcode(
            gambar_qr,
            kode_barang
        )
