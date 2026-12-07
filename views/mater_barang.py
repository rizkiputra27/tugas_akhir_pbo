from PyQt5.QtWidgets import QWidget, QLabel, QHBoxLayout, QPushButton, QComboBox,QVBoxLayout,QFrame, QGridLayout,QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView
from PyQt5.QtCore import Qt

class MasterBarang(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(35,25,35,25)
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
        form.setContentsMargins(25,20,25,20)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(12)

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

        self.nama_barang = QLineEdit()
        self.nama_barang.setPlaceholderText("Masukkan nama barang")

        self.satuan = QComboBox()
        self.satuan.addItems([
            "pcs",
            "Kg",
            "ml",
            "pasang",
            "set"
        ])

        self.stok = QLineEdit()
        self.stok.setPlaceholderText("Masukkan stok barang")

        self.stok_min = QLineEdit()
        self.stok_min.setPlaceholderText("Masukkan stok minimum")

        input_list = [
            self.kategori,
            self.nama_barang,
            self.satuan,
            self.stok,
            self.stok_min
        ]

        label_input = [
            "Kategori",
            "Nama",
            "Satuan",
            "Stok",
            "Stok Minimum"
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

            form.addWidget(label,i,0)
            form.addWidget(input_list[i],i,1)

        form.setColumnStretch(1,1)


        self.btn_simpan = QPushButton("Tambah")
        self.btn_simpan.setMinimumSize(150,50)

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

        tombol = QHBoxLayout()
        tombol.addWidget(self.btn_simpan)

        tombol.addStretch()

        form.addLayout(tombol, 7, 0, 1, 2)

        layout.addWidget(frameInput)

        # Tabel

        judul_tabel = QLabel("Daftar Barang")

        judul_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)

        layout.addWidget(judul_tabel)

        self.tabel = QTableWidget()
        self.tabel.setColumnCount(6)

        self.tabel.setHorizontalHeaderLabels([
            "ID",
            "Kategori",
            "Nama Barang",
            "Satuan",
            "Stok",
            "Stok Minimum"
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