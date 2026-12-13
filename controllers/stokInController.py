from PyQt5.QtWidgets import QMessageBox,QTableWidgetItem
from PyQt5.QtCore import Qt

from models.getBarang import getBarang
from models.supplier import SupplierModel
from models.getGudang import getGudang

class StokInController:
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.getBarang = getBarang()
        self.getSup = SupplierModel()
        self.getGudang = getGudang()
        self.muat_data_stokIn()
        
        self.muat_data_dropdown()

        self.view.btn_simpan.clicked.connect(self.barang_masuk)
        self.view.btn_reset.clicked.connect(self.kosongkan_form)

    def muat_data_dropdown(self):
        # 1. Isi ComboBox Barang
        data = self.getBarang.ambil_barang()
        data_sup = self.getSup.get_all()
        data_gudang = self.getGudang.ambil_gudang()
        self.view.barang.clear()
        self.view.supplier.clear()
        self.view.gudang.clear()

        for row in data:
            # Gunakan nama kolom dari database Anda
            self.view.barang.addItem(str(row['nama_barang']), row['id_barang'])

        self.view.barang.setCurrentIndex(-1)

        for row in data_sup:
            self.view.supplier.addItem(str(row["nama_supplier"]), row["id_supplier"])

        self.view.supplier.setCurrentIndex(-1)

        for row in data_gudang:
            self.view.gudang.addItem(str(row["nama"]), row["id_gd"])

        self.view.gudang.setCurrentIndex(-1)


    def barang_masuk(self):
        tanggal = self.view.tanggal.text().strip()
        jumlah = self.view.jumlah.text().strip()
        keterangan = self.view.keterangan.text().strip()

        # 2. Mengambil data teks dari QComboBox (.currentText())
        id_barang = self.view.barang.currentData()

        # Cadangan: Jika user mengetik manual / klik dari popup auto-complete
        # cari indeks berdasarkan teks yang diketik
        if id_barang is None:
            teks_barang = self.view.barang.currentText().strip()
            index_barang = self.view.barang.findText(teks_barang, Qt.MatchFixedString)
            if index_barang >= 0:
                id_barang = self.view.barang.itemData(index_barang)

        # Validasi jika barang benar-benar tidak ada di database
        if id_barang is None:
            QMessageBox.warning(self.view, "Peringatan", "Barang tidak ditemukan di daftar!")
            return
        
        supplier = self.view.supplier.currentData()
        gudang = self.view.gudang.currentData()

        if not tanggal or not jumlah or not keterangan:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkap informasi terlebih dahulu"
            )
            return

        try:
            stokMasuk = int(jumlah)

            if stokMasuk < 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok masuk tidak boleh < 0"
                )
                return

            insert_stok = self.model.tambah_barang_masuk(
                supplier,
                tanggal,
                id_barang,
                keterangan,
                jumlah
            )

            if insert_stok:
                QMessageBox.information(
                    self.view,
                    "Infromasi",
                    "Data berhasil disimpan"
                )
                self.muat_data_stokIn()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Barang gagal ditambahkan"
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

    def muat_data_stokIn(self):
        data = self.model.ambil_stokIn()

        self.view.tabel.setRowCount(len(data))

        for baris, item in enumerate(data):
            self.view.tabel.setItem(
                baris, 0,
                QTableWidgetItem(str(item["id_masuk"]))
            )
            self.view.tabel.setItem(
                baris, 1,
                QTableWidgetItem(item["nama_supplier"])
            )
            self.view.tabel.setItem(
                baris, 2,
                QTableWidgetItem(item["username"])
            )
            self.view.tabel.setItem(
                baris, 3,
                QTableWidgetItem(str(item["tanggal"]))
            )
            self.view.tabel.setItem(
                baris, 4,
                QTableWidgetItem(item["nama_barang"])
            )
            self.view.tabel.setItem(
                baris, 5,
                QTableWidgetItem(item["keterangan"])
            )
            self.view.tabel.setItem(
                baris, 6,
                QTableWidgetItem(str(item["jumlah"]))
            )


    def kosongkan_form(self):
        self.view.barang.setCurrentIndex(-1)
        self.view.supplier.setCurrentIndex(-1)
        self.view.gudang.setCurrentIndex(-1)

        self.view.jumlah.clear()
        self.view.keterangan.clear()

        self.view.tabel.clearSelection()