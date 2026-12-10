from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTableWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView
)


class Laporan(QWidget):
    def __init__(self):
        super().__init__()

        # Layout utama
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(18)

        # Judul
        judul = QLabel("LAPORAN INVENTARIS")
        judul.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul)

        # Card filter
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #D0D0D0;
                border-radius: 10px;
            }
        """)

        form = QGridLayout(card)
        form.setContentsMargins(20, 20, 20, 20)
        form.setHorizontalSpacing(15)
        form.setVerticalSpacing(15)

        # Jenis laporan
        self.jenis_laporan = QComboBox()
        self.jenis_laporan.addItems([
            "Pilih Jenis Laporan",
            "Laporan Stok Barang",
            "Laporan Barang Masuk",
            "Laporan Barang Keluar"
        ])

        # Tanggal
        self.tanggal_awal = QLineEdit()
        self.tanggal_awal.setPlaceholderText(
            "Masukkan tanggal awal"
        )

        self.tanggal_akhir = QLineEdit()
        self.tanggal_akhir.setPlaceholderText(
            "Masukkan tanggal akhir"
        )

        input_list = [
            self.jenis_laporan,
            self.tanggal_awal,
            self.tanggal_akhir
        ]

        nama_input = [
            "Jenis Laporan",
            "Tanggal Awal",
            "Tanggal Akhir"
        ]

        # Membuat form
        for i in range(len(input_list)):

            label = QLabel(nama_input[i])
            label.setStyleSheet("""
                font-size: 15px;
                color: #444444;
                border: none;
            """)

            input_list[i].setMinimumHeight(40)

            input_list[i].setStyleSheet("""
                QLineEdit, QComboBox {
                    background-color: #FAFAFA;
                    border: 1px solid #BDBDBD;
                    padding: 7px;
                    font-size: 14px;
                    border-radius: 4px;
                }
            """)

            form.addWidget(label, i, 0)
            form.addWidget(input_list[i], i, 1)

        form.setColumnStretch(1, 1)

        # Tombol
        self.btn_tampilkan = QPushButton("Tampilkan")
        self.btn_reset = QPushButton("Reset")
        self.btn_cetak = QPushButton("Cetak Laporan")

        tombol_list = [
            self.btn_tampilkan,
            self.btn_reset,
            self.btn_cetak
        ]

        warna = [
            "#006994",
            "#777777",
            "#1F3F66"
        ]

        for i in range(len(tombol_list)):
            tombol_list[i].setMinimumHeight(40)
            tombol_list[i].setStyleSheet(f"""
                QPushButton {{
                    background-color: {warna[i]};
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 14px;
                    padding: 5px;
                }}

                QPushButton:hover {{
                    background-color: #315B88;
                }}
            """)

        tombol = QHBoxLayout()
        tombol.addWidget(self.btn_tampilkan)
        tombol.addWidget(self.btn_reset)
        tombol.addWidget(self.btn_cetak)
        tombol.addStretch()

        form.addLayout(tombol, 3, 0, 1, 2)

        layout.addWidget(card)

        # Judul tabel
        judul_tabel = QLabel("Hasil Laporan")
        judul_tabel.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #252525;
        """)

        layout.addWidget(judul_tabel)

        # Tabel laporan
        self.tabel = QTableWidget()
        self.tabel.setColumnCount(5)

        self.tabel.setHorizontalHeaderLabels([
            "Tanggal",
            "Nama Barang",
            "Jenis Transaksi",
            "Jumlah",
            "Gudang"
        ])

        self.tabel.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabel.setAlternatingRowColors(True)
        self.tabel.setMinimumHeight(250)

        self.tabel.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #EAF1F8;
                gridline-color: #D0D0D0;
                font-size: 13px;
            }

            QHeaderView::section {
                background-color: #1F3F66;
                color: white;
                padding: 10px;
                font-weight: bold;
                border: none;
            }
        """)

        layout.addWidget(self.tabel)

        layout.addStretch()

        # Tombol reset
        self.btn_reset.clicked.connect(self.reset_form)

    # Fungsi reset
    def reset_form(self):
        self.jenis_laporan.setCurrentIndex(0)
        self.tanggal_awal.clear()
        self.tanggal_akhir.clear()
        self.tabel.setRowCount(0)