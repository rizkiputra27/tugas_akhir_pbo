from PyQt5.QtWidgets import QWidget, QMessageBox, QLabel, QHBoxLayout, QPushButton, QComboBox,QVBoxLayout,QFrame, QGridLayout,QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView
from PyQt5.QtCore import Qt


class BarangController:
    def __init__(self,view,model):
        self.view = view
        self.model = model

        if hasattr(self.view, "btn_simpan"):
            self.view.btn_simpan.clicked.connect(self.tambah_barang)
        print("Controller berhasil dibuat")
        print("Tombol ditemukan:", hasattr(self.view, "btn_simpan"))

    def tambah_barang(self):
        kategori = self.view.kategori.currentText()
        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_string = self.view.stok.text().strip()
        stokMin_string = self.view.stok_min.text().strip()


        if not nama or not stok_string or not stokMin_string:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama barang,stok dan stok minimum harus diisi"
            )
            return

        if kategori is None or satuan is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Isi pilihan untuk kategori dan satuan barang"
            )
            return

        try:
            stok = int(stok_string)
            stokMin = int(stokMin_string)

            if stok <= 0 or stokMin <= 0:
                QMessageBox.warning(
                    self.view,
                    "peringatan",
                    "Stok dan Stok minimum tidak boleh kosong"
                )
                return

            insert_barang = self.model.tambahBarang(
                kategori,
                nama,
                satuan,
                stok,
                stokMin
            )

            if insert_barang:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Barang berhasil ditambahkan"
                )
            else:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Barang gagal ditambahkan"
                )
        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Stok dan Stok minimum harus berupa angka"
            )
        except Exception as e:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Kesalahan",
                str(e)
            )


