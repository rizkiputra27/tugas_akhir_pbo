from PyQt5.QtWidgets import QMessageBox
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
        # 1. Mengambil data dari QLineEdit (.text())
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
        
        supplier = self.view.supplier.currentText()
        gudang = self.view.gudang.currentText()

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

        except:
            pass


    def kosongkan_form(self):

        self.view.tanggal.clear()
        self.view.jumlah.clear()
        self.view.keterangan.clear()
        self.view.barang.clear(0)
        self.view.supplier.clear(0)
        self.view.gudang.clear(0)

        self.view.tabel.clearSelection()