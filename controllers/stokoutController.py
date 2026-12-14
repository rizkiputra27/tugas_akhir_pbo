from PyQt5.QtWidgets import QMessageBox, QTableWidgetItem

from models.getBarang import getBarang
from models.getGudang import getGudang


class StokOutController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        self.getBarang = getBarang()
        self.getGudang = getGudang()

        self.muat_data_stokOut()
        self.muat_data_dropdown()

        self.view.btn_simpan.clicked.connect(self.barang_keluar)
        self.view.btn_reset.clicked.connect(self.kosongkan_form)


    def muat_data_dropdown(self):
        # 1. Isi ComboBox Barang
        data = self.getBarang.ambil_barang()
        data_gudang = self.getGudang.ambil_gudang()
        self.view.barang.clear()
        self.view.supplier.clear()
        self.view.gudang.clear()

        for row in data:
            # Gunakan nama kolom dari database Anda
            self.view.barang.addItem(str(row['nama_barang']), row['id_barang'])

        self.view.barang.setCurrentIndex(-1)

        self.view.supplier.setCurrentIndex(-1)

        for row in data_gudang:
            self.view.gudang.addItem(str(row["nama"]), row["id_gd"])

        self.view.gudang.setCurrentIndex(-1)

    def barang_keluar(self):
        tanggal = self.view.tanggal.text().strip()
        jumlah = self.view.jumlah.text().strip()
        tujuan = self.view.tujuan.text().strip()
        keterangan = self.view.keterangan.text().strip()

        # Mengambil ID barang dari ComboBox
        id_barang = self.view.barang.currentData()

        gudang = self.view.gudang.currentData()

        # Validasi data
        if not tanggal or not jumlah:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkapi tanggal dan jumlah terlebih dahulu"
            )
            return

        if id_barang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Silakan pilih barang terlebih dahulu"
            )
            return

        if gudang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Silakan pilih gudang terlebih dahulu"
            )
            return

        try:
            stokKeluar = int(jumlah)

            if stokKeluar <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Jumlah barang keluar harus lebih dari 0"
                )
                return

            # Menyimpan transaksi barang keluar
            insert_stok = self.model.tambah_barang_keluar(
                tanggal,
                id_barang,
                stokKeluar
            )

            if insert_stok:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data barang keluar berhasil disimpan"
                )

                self.kosongkan_form()
                self.muat_data_stokOut()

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
                QTableWidgetItem("-")
            )

            self.view.tabel.setItem(
                baris, 3,
                QTableWidgetItem(str(item["jumlah"]))
            )

            self.view.tabel.setItem(
                baris, 4,
                QTableWidgetItem("-")
            )


    def kosongkan_form(self):
        self.view.tanggal.clear()

        self.view.barang.setCurrentIndex(-1)
        self.view.gudang.setCurrentIndex(-1)

        self.view.jumlah.clear()
        self.view.tujuan.clear()
        self.view.keterangan.clear()

        self.view.tabel.clearSelection()