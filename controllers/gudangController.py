
from PyQt5.QtWidgets import QMessageBox


class GudangController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        self.view.btn_simpan.clicked.connect(
            self.tambah_gudang
        )

        # Memuat data ketika controller dibuat
        self.load_data()

    def tambah_gudang(self):

        # Mengambil data dari View
        nama = self.view.nama_gd.text().strip()
        alamat = self.view.alamat.text().strip()
        status = self.view.status.currentText()

        # Validasi nama gudang
        if not nama:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama Gudang tidak boleh kosong"
            )
            return

        # Validasi alamat
        if not alamat:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Masukkan alamat gudang terlebih dahulu"
            )
            return

        try:
            # Memanggil Model
            insert_gudang = self.model.tambahGudang(
                nama,
                alamat,
                status
            )

            if insert_gudang:
                QMessageBox.information(
                    self.view,
                    "Berhasil",
                    "Data gudang berhasil ditambahkan"
                )

                self.kosongkan_form()
                self.load_data()

            else:
                QMessageBox.warning(
                    self.view,
                    "Gagal",
                    "Data gudang gagal ditambahkan"
                )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Terjadi kesalahan: {e}"
            )

    def load_data(self):
        try:
            data = self.model.getGudang()
            self.view.muat_tabel(data)

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data gudang: {e}"
            )

    def kosongkan_form(self):
        self.view.nama_gd.clear()
        self.view.alamat.clear()
        self.view.status.setCurrentIndex(0)
