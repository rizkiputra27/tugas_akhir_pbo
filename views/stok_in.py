from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTableWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QFrame, QHeaderView
)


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
        self.tanggal.setPlaceholderText("Masukkan tanggal Barang Masuk")

        self.barang = QComboBox()
        self.barang.addItem("Pilih barang Yang masuk")

        self.supplier = QComboBox()
        self.supplier.addItem("Pilih supplier")

        self.gudang = QComboBox()
        self.gudang.addItem("Pilih gudang")

        self.rak = QComboBox()
        self.rak.addItem("Pilih rak")

        self.jumlah = QLineEdit()
        self.jumlah.setPlaceholderText("Masukkan jumlah barang yang masuk")

        self.keterangan = QLineEdit()
        self.keterangan.setPlaceholderText("Tulisakan keterangan")

        input_list = [
            self.tanggal,
            self.barang,
            self.supplier,
            self.gudang,
            self.rak,
            self.jumlah,
            self.keterangan
        ]

        nama_input = [
            "Tanggal",
            "Barang",
            "Supplier",
            "Gudang",
            "Rak",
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
        btn_simpan = QPushButton("Simpan")
        btn_reset = QPushButton("Reset")

        btn_simpan.setMinimumSize(175, 50)
        btn_reset.setMinimumSize(175, 50)

        btn_simpan.setStyleSheet("""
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

        btn_reset.setStyleSheet("""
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
        tombol.addWidget(btn_simpan)
        tombol.addWidget(btn_reset)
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
        self.tabel.setColumnCount(5)

        self.tabel.setHorizontalHeaderLabels([
            "Tanggal",
            "Barang",
            "Supplier",
            "Gudang/Rak",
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

        btn_reset.clicked.connect(self.reset_form)

    def reset_form(self):
        self.tanggal.clear()
        self.barang.setCurrentIndex(0)
        self.supplier.setCurrentIndex(0)
        self.gudang.setCurrentIndex(0)
        self.rak.setCurrentIndex(0)
        self.jumlah.clear()
        self.keterangan.clear()