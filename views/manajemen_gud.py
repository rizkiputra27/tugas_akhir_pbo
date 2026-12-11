import sys

from PyQt5.QtWidgets import (
    QApplication, QWidget, QFrame,
    QPushButton, QVBoxLayout,
    QHBoxLayout, QLabel, QGridLayout,
    QLineEdit, QHeaderView,
    QTableWidget, QTableWidgetItem, QRadioButton
)

class ManajemenGudang(QWidget):
    def __init__(self):
        super().__init__()


        layout = QVBoxLayout(self)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(18)

        judul = QLabel("Manajemen Gudang")
        judul.setStyleSheet("""
            font-size : 30px;
            font-weight: bold;
            color: black;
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

        self.nama_gd = QLineEdit()
        self.nama_gd.textChanged.connect(lambda text: self.nama_gd.setText(text.upper()))
        self.nama_gd.setPlaceholderText("Masukkan nama Gudang mis: A,B,C dst")

        self.alamat = QLineEdit()
        self.alamat.setPlaceholderText("Masukkan alamat gudang")

        self.rb_aktif = QRadioButton("Aktif")
        self.rb_nonaktif = QRadioButton("Nonaktif")
        self.rb_aktif.setChecked(True)

        input_list = [
            self.nama_gd,
            self.alamat
        ]

        label_input = [
            "Nama",
            "Alamat"
        ]

        for i in range(len(input_list)):
            label = QLabel(label_input[i])
            label.setStyleSheet("""
                font-size: 17px;
                color: #444444;
                border: none;
            """)

            input_list[i].setMinimumHeight(42)
            input_list[i].setStyleSheet("""
                QLineEdit {
                    background-color: #FAFAFA;
                    border: 1px solid #BDBDBD;
                    padding: 7px;
                    font-size: 15px;
                    border-radius: 3px; 
                }
            """)

            form.addWidget(label, i, 0)
            form.addWidget(input_list[i], i, 1)

        label_status = QLabel("Status")
        label_status.setStyleSheet("""
            font-size: 17px;
            color: #444444;
            border: none;
        """)

        layout_rb = QHBoxLayout()
        layout_rb.addWidget(self.rb_aktif)
        layout_rb.addWidget(self.rb_nonaktif)
        layout_rb.addStretch()

        form.addWidget(label_status, 2, 0)
        form.addLayout(layout_rb, 2, 1)
        form.setColumnStretch(1, 1)

        self.btn_simpan = QPushButton("Tambah")
        self.btn_edit = QPushButton("Edit")
        self.btn_hapus = QPushButton("Hapus")

        self.btn_simpan.setMinimumSize(120, 50)
        self.btn_edit.setMinimumSize(120, 50)
        self.btn_hapus.setMinimumSize(120, 50)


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

        self.btn_hapus.setStyleSheet("""
            QPushButton {
                background-color: #D93636;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 17px;
            }
            QPushButton:hover {
                background-color: #B52B2B;
            }
        """)

        tombol = QHBoxLayout()

        tombol.addWidget(self.btn_simpan)
        tombol.addWidget(self.btn_edit)
        tombol.addWidget(self.btn_hapus)

        tombol.addStretch()

        form.addLayout(tombol, 6, 0, 1, 2)

        layout.addWidget(frameInput)

        # Tabel
        judul_tabel = QLabel("Daftar Gudang")
        judul_tabel.setStyleSheet("""
            color: #888888;
            font-size: 20px;
        """)
        layout.addWidget(judul_tabel)

        self.tabel = QTableWidget()
        self.tabel.cellClicked.connect(self.isi_form_dari_tabel)
        self.tabel.setColumnCount(4)
        self.tabel.setHorizontalHeaderLabels([
            "ID",
            "Nama",
            "Alamat",
            "Status"
        ])
        self.tabel.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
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

    def isi_form_dari_tabel(self, row, _col):

        def _teks(c):
            item = self.tabel.item(row, c)
            return item.text() if item else ""

        # Mengambil ID Gudang
        id_teks = _teks(0)

        self.selected_id_gudang = (
            int(id_teks) if id_teks.isdigit() else None
        )

        # Mengembalikan data ke input
        self.nama_gd.setText(_teks(1))
        self.alamat.setText(_teks(2))

        # Mengembalikan data ke Radio Button
        status = _teks(3)

        if status == "Aktif":
            self.rb_aktif.setChecked(True)
            self.rb_nonaktif.setChecked(False)

        elif status == "Nonaktif":
            self.rb_aktif.setChecked(False)
            self.rb_nonaktif.setChecked(True)

    def muat_tabel(self, data):
        self.tabel.setRowCount(0)
        if not isinstance(data, list):
            return

        for row_idx, row_data in enumerate(data):
            self.tabel.insertRow(row_idx)
            nilai_kolom = [
                row_data.get("id_gd", ""),
                row_data.get("nama", ""),
                row_data.get("alamat", ""),
                row_data.get("status", "")
            ]
            for col_idx, nilai in enumerate(nilai_kolom):
                self.tabel.setItem(row_idx, col_idx, QTableWidgetItem(str(nilai)))
