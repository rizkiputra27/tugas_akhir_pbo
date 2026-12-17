from PyQt5.QtWidgets import QMessageBox
from controllers.barangController import BarangController


class GudangController:
    def __init__(self, view, model, main_controller, barang_controller):
        self.view = view
        self.model = model
        self.main_controller = main_controller
        self.barang_controller = barang_controller

        self.view.btn_simpan.clicked.connect(
            self.tambah_gudang
        )
        self.view.btn_edit.clicked.connect(self.edit_gudang)
        self.view.btn_hapus.clicked.connect(self.hapus_gudang)

        # Memuat data ketika controller dibuat
        self.load_data()

    def tambah_gudang(self):

        # Mengambil data dari View
        nama = self.view.nama_gd.text().strip()
        alamat = self.view.alamat.text().strip()
        if self.view.rb_aktif.isChecked():
            status = "Aktif"
        elif self.view.rb_nonaktif.isChecked():
            status = "Nonaktif"
        else:
            status = ""  # Atau tampilkan peringatan jika belum ada yang dipilih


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

        # Validasi status
        if not status:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih status gudang terlebih dahulu"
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
                self.barang_controller.muat_data_dropdown()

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
            data = self.model.ambil_gudang()
            self.view.muat_tabel(data)

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data gudang: {e}"
            )

    def edit_gudang(self):
    
            id_gudang = self.view.selected_id_gudang
    
            if id_gudang is None:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Pilih barang dari tabel terlebih dahulu"
                )
                return
    
            nama = self.view.nama_gd.text().strip()
            alamat = self.view.alamat.text().strip()
            if self.view.rb_aktif.isChecked():
                status = "Aktif"
            elif self.view.rb_nonaktif.isChecked():
                status = "Nonaktif"
            else:
                status = "" 
    
            if not nama or not alamat:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Lengkapi semua input terlebih dahulu"
                )
                return
    
            try:
    
                konfirmasi = QMessageBox.question(
                    self.view,
                    "Konfirmasi",
                    "Apakah kamu yakin ingin mengubah data gudang ini?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No
                )
    
                if konfirmasi != QMessageBox.Yes:
                    return
    
                berhasil = self.model.updateGudang(
                    id_gudang,
                    nama,
                    alamat,
                    status
                )
    
                if berhasil:
                    QMessageBox.information(
                        self.view,
                        "Berhasil",
                        "Data gudang berhasil diperbarui"
                    )
    
                    self.kosongkan_form()
                    self.load_data()
                    self.barang_controller.muat_data_dropdown()
    
                else:
                    QMessageBox.warning(
                        self.view,
                        "Gagal",
                        "Data gudang gagal diperbarui"
                    )
    
            except Exception as e:
                QMessageBox.critical(
                    self.view,
                    "Kesalahan",
                    str(e)
                )

    def hapus_gudang(self):
    
            id_gudang = self.view.selected_id_gudang
    
            if id_gudang is None:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Pilih barang yang ingin dihapus"
                )
                return
    
            konfirmasi = QMessageBox.question(
                self.view,
                "Konfirmasi Hapus",
                "Apakah kamu yakin ingin menghapus gudang ini?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
    
            if konfirmasi != QMessageBox.Yes:
                return
    
            try:
                berhasil = self.model.hapusGudang(id_gudang)
    
                if berhasil:
                    QMessageBox.information(
                        self.view,
                        "Berhasil",
                        "Gudang berhasil dihapus"
                    )
    
                    self.kosongkan_form()
                    self.load_data()
                    self.barang_controller.muat_data_dropdown()
    
                else:
                    QMessageBox.warning(
                        self.view,
                        "Gagal",
                        "Gudang gagal dihapus"
                    )
    
            except Exception as e:
                QMessageBox.critical(
                    self.view,
                    "Kesalahan",
                    str(e)
                )

    def kosongkan_form(self):
        self.view.nama_gd.clear()
        self.view.alamat.clear()
        self.view.rb_aktif.setChecked(True)
