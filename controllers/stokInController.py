from PyQt5.QtWidgets import QMessageBox,QTableWidgetItem
from PyQt5.QtCore import Qt
import traceback

from models.getBarang import getBarang
from models.supplier import SupplierModel
from models.getGudang import getGudang

class StokInController:
    def __init__(self, view, model,main_controller):
        try:
            self.view = view
            self.model = model
            self.main_controller = main_controller

            self.getBarang = getBarang()
            self.getGudang = getGudang()
            self.getSup = SupplierModel()

            self.muat_data_stokIn()
            self.muat_data_dropdown()

            self.view.btn_simpan.clicked.connect(self.barang_masuk)
            self.view.btn_reset.clicked.connect(self.kosongkan_form)
        except Exception:
            traceback.print_exc()

    def muat_data_dropdown(self):
        # 1. Isi ComboBox Barang
        data = self.getBarang.ambil_barang()
        data_gudang = self.getGudang.ambil_gudang()
        data_supplier = self.getSup.get_all()
        self.view.barang.clear()
        self.view.supplier.clear()
        self.view.gudang.clear()

        for row in data:
            # Gunakan nama kolom dari database Anda
            self.view.barang.addItem(str(row['nama_barang']), row['id_barang'])

        self.view.barang.setCurrentIndex(-1)


        for row in data_gudang:
            self.view.gudang.addItem(str(row["nama"]), row["id_gd"])

        self.view.gudang.setCurrentIndex(-1)

        for row in data_supplier:
            self.view.supplier.addItem(str(row["nama_supplier"]),row["id_supplier"])

        self.view.supplier.setCurrentIndex(-1)


    def barang_masuk(self):
        tanggal = self.view.tanggal.text().strip()
        jumlah = self.view.jumlah.text().strip()
        keterangan = self.view.keterangan.text().strip()

        # 2. Mengambil data teks dari QComboBox (.currentText())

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


        # Ambil teks supplier yang terlihat
        teks_supplier = self.view.supplier.currentText().strip()

        # Cari teks yang sama persis di daftar ComboBox
        index_supplier = self.view.supplier.findText(
            teks_supplier,
            Qt.MatchExactly | Qt.MatchCaseSensitive
        )

        # Jika tidak ditemukan
        if index_supplier == -1:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Supplier tidak ditemukan dalam daftar!"
            )
            return

        # Ambil ID berdasarkan indeks yang ditemukan
        supplier = self.view.supplier.itemData(index_supplier)

        if supplier is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "ID Supplier tidak ditemukan!"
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
                self.main_controller.controller_dashboard.update_dashboard()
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
                str(e),
                traceback.print_exc() 
            )

    def muat_data_stokIn(self):
        data = self.model.ambil_stokIn()

        self.view.tabel.setRowCount(len(data))

        for baris, item in enumerate(data):
            kolom = [
                "id_masuk",
                "nama_supplier",
                "username",
                "tanggal",
                "nama_barang",
                "keterangan",
                "jumlah"
            ]

            for index, nama_kolom in enumerate(kolom):
                nilai = item.get(nama_kolom)

                self.view.tabel.setItem(
                    baris,
                    index,
                    QTableWidgetItem("" if nilai is None else str(nilai))
                )


    def kosongkan_form(self):
        self.view.barang.setCurrentIndex(-1)
        self.view.supplier.setCurrentIndex(-1)
        self.view.gudang.setCurrentIndex(-1)

        self.view.jumlah.clear()
        self.view.keterangan.clear()

        self.view.tabel.clearSelection()