import sys

from PyQt5.QtWidgets import (
    QApplication, QWidget, QFrame, QLabel,
    QLineEdit, QPushButton, QTableWidget,
    QHeaderView, QVBoxLayout, QHBoxLayout,
    QStackedWidget
)


class ManajemenSup(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Manajemen Supplier")
        self.resize(800, 500)
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Header judul halaman
        lbl_judul = QLabel("Manajemen Data Supplier")
        lbl_judul.setStyleSheet("font-size: 18px; font-weight: bold;")
        main_layout.addWidget(lbl_judul)

        # Container form & tombol aksi
        form_frame = QFrame()
        form_frame.setFrameShape(QFrame.StyledPanel)
        form_layout = QVBoxLayout(form_frame)
        form_layout.setContentsMargins(15, 15, 15, 15)
        form_layout.setSpacing(10)

        input_row = QHBoxLayout()
        lbl_nama = QLabel("Nama Supplier:")
        self.input_nama_supplier = QLineEdit()
        self.input_nama_supplier.setPlaceholderText("Masukkan nama supplier...")

        input_row.addWidget(lbl_nama)
        input_row.addWidget(self.input_nama_supplier)
        form_layout.addLayout(input_row)

        btn_row = QHBoxLayout()
        self.btn_tambah = QPushButton("Tambah")
        self.btn_edit = QPushButton("Edit")
        self.btn_hapus = QPushButton("Hapus")
        self.btn_reset = QPushButton("Reset")

        btn_row.addWidget(self.btn_tambah)
        btn_row.addWidget(self.btn_edit)
        btn_row.addWidget(self.btn_hapus)
        btn_row.addWidget(self.btn_reset)
        form_layout.addLayout(btn_row)

        main_layout.addWidget(form_frame)

        # Tabel daftar supplier (2 kolom sesuai struktur tabel supplier)
        self.table_supplier = QTableWidget(0, 2)
        self.table_supplier.setHorizontalHeaderLabels(["ID Supplier", "Nama Supplier"])
        self.table_supplier.setSelectionBehavior(QTableWidget.SelectRows)
        self.table_supplier.setSelectionMode(QTableWidget.SingleSelection)
        self.table_supplier.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table_supplier.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)

        main_layout.addWidget(self.table_supplier)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ManajemenSup()
    window.show()
    sys.exit(app.exec_())