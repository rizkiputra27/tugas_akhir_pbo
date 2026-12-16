from PyQt5.QtWidgets import QMessageBox, QTableWidgetItem
from PyQt5.QtCore import Qt

from models.getBarang import getBarang
from models.getGudang import getGudang


class StokOutController:
    def __init__(self, view, model,main_controller):
        self.view = view
        self.model = model
        self.main_controller = main_controller

        self.getBarang = getBarang()
        self.getGudang = getGudang()

        self.muat_data_stokOut()
        self.muat_data_dropdown()

        self.view.btn_simpan.clicked.connect(self.barang_keluar)
        self.view.btn_reset.clicked.connect(self.kosongkan_form)


    def muat_data_dropdown(self):
        # 1. Mengambil data barang dan gudang
        data = self.getBarang.ambil_barang()
        data_gudang = self.getGudang.ambil_gudang()

        self.view.barang.clear()
        self.view.gudang.clear()

        # 2. Mengisi ComboBox Barang
        for row in data:
            self.view.barang.addItem(
                str(row["nama_barang"]),
                row["id_barang"]
            )

        self.view.barang.setCurrentIndex(-1)

        # 3. Mengisi ComboBox Gudang
        for row in data_gudang:
            self.view.gudang.addItem(
                str(row["nama"]),
                row["id_gd"]
            )

        self.view.gudang.setCurrentIndex(-1)


    def barang_keluar(self):
        tanggal = self.view.tanggal.text().strip()
        jumlah = self.view.jumlah.text().strip()
        tujuan = self.view.tujuan.text().strip()
        keterangan = self.view.keterangan.text().strip()

        # Validasi Barang
        teks_barang = self.view.barang.currentText().strip()

        index_barang = self.view.barang.findText(
            teks_barang,
            Qt.MatchExactly | Qt.MatchCaseSensitive
        )

        if index_barang == -1:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Barang tidak ditemukan di daftar!"
            )
            return

        id_barang = self.view.barang.itemData(index_barang)

        if id_barang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "ID Barang tidak ditemukan!"
            )
            return

        # Validasi Gudang
        teks_gudang = self.view.gudang.currentText().strip()

        index_gudang = self.view.gudang.findText(
            teks_gudang,
            Qt.MatchExactly | Qt.MatchCaseSensitive
        )

        if index_gudang == -1:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Gudang tidak ditemukan di daftar!"
            )
            return

        id_gudang = self.view.gudang.itemData(index_gudang)

        if id_gudang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "ID Gudang tidak ditemukan!"
            )
            return

        # Validasi Form
        if not tanggal or not jumlah or not tujuan or not keterangan:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkapi informasi terlebih dahulu"
            )
            return

        try:
            stokKeluar = int(jumlah)

            if stokKeluar <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok keluar harus lebih dari 0"
                )
                return

            # Menyimpan barang keluar
            insert_stok = self.model.tambah_barang_keluar(
                tanggal,
                id_barang,
                id_gudang,
                stokKeluar,
                tujuan,
                keterangan
            )

            if insert_stok:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data barang keluar berhasil disimpan"
                )

                self.kosongkan_form()
                self.muat_data_stokOut()
                self.main_controller.controller_dashboard.update_dashboard()

            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Barang gagal dikeluarkan. Periksa stok barang!"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Jumlah harus berupa angka"
            )

        except Exception as e:
            QMessageBox.warning(
                self.view,
                "Kesalahan",
                str(e)
            )


    def muat_data_stokOut(self):
        data = self.model.ambil_stokOut()

        self.view.tabel.setRowCount(len(data))

        for baris, item in enumerate(data):
            self.view.tabel.setItem(
                baris, 0,
                QTableWidgetItem(str(item["tanggal"]))
            )

            self.view.tabel.setItem(
                baris, 1,
                QTableWidgetItem(item["nama_barang"])
            )

            self.view.tabel.setItem(
                baris, 2,
                QTableWidgetItem(item["username"])
            )

            self.view.tabel.setItem(
                baris, 3,
                QTableWidgetItem(str(item["jumlah"]))
            )

            self.view.tabel.setItem(
                baris, 4,
                QTableWidgetItem(item["tujuan"])
            )

            self.view.tabel.setItem(
                baris,5,
                QTableWidgetItem(item["keterangan"])
            )


    def kosongkan_form(self):

        self.view.barang.setCurrentIndex(-1)
        self.view.gudang.setCurrentIndex(-1)

        self.view.jumlah.clear()
        self.view.tujuan.clear()
        self.view.keterangan.clear()

        self.view.tabel.clearSelection()