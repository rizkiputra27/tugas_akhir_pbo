
from PyQt5.QtWidgets import QMessageBox
import traceback


class BarangController:
    def __init__(self, view, model,main_controller):
        self.view = view
        self.model = model
        self.main_controller = main_controller

        # Menghubungkan tombol
        self.view.btn_simpan.clicked.connect(self.tambah_barang)
        self.view.btn_edit.clicked.connect(self.edit_barang)
        self.view.btn_hapus.clicked.connect(self.hapus_barang)

        # Memuat data ketika halaman dibuka
        self.load_data()

    # =========================
    # TAMBAH BARANG
    # =========================
    def tambah_barang(self):

        kategori = self.view.kategori.currentText()
        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_string = str(0)
        stokMin_string = self.view.stok_min.text().strip()

        if not nama or not stokMin_string:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama barang dan stok minimum harus diisi"
            )
            return

        if not kategori or not satuan:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Isi pilihan kategori dan satuan barang"
            )
            return

        try:
            stok = int(stok_string)
            stokMin = int(stokMin_string)

            if stok < 0 or stokMin <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok tidak boleh negatif dan stok minimum harus lebih dari 0"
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

                self.kosongkan_form()
                self.load_data()
                self.main_controller.controller_dashboard.update_dashboard()

            else:
                QMessageBox.warning(
                    self.view,
                    "Informasi",
                    "Barang gagal ditambahkan"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Stok minimum harus berupa angka"
            )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                traceback.print_exc() 
            )

    # =========================
    # LOAD DATA
    # =========================
    def load_data(self):

        try:
            data = self.model.ambil_barang()


            if isinstance(data, str):
                raise Exception(data)

            self.view.muat_tabel(data)

            print(
                "Jumlah baris tabel:",
                self.view.tabel.rowCount()
            )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data barang: {e}",
                traceback.print_exc() 
            )

    # =========================
    # EDIT BARANG
    # =========================
    def edit_barang(self):

        id_barang = self.view.selected_id_barang

        if id_barang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih barang dari tabel terlebih dahulu"
            )
            return

        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_min_string = self.view.stok_min.text().strip()

        if not nama or not stok_min_string:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkapi semua input terlebih dahulu"
            )
            return

        try:
            stok_min = int(stok_min_string)

            if stok_min <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok minimum harus lebih dari 0"
                )
                return

            konfirmasi = QMessageBox.question(
                self.view,
                "Konfirmasi",
                "Apakah kamu yakin ingin mengubah data barang ini?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if konfirmasi != QMessageBox.Yes:
                return

            berhasil = self.model.updateBarang(
                id_barang,
                nama,
                satuan,
                stok_min
            )

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Berhasil",
                    "Data barang berhasil diperbarui"
                )

                self.kosongkan_form()
                self.load_data()

            else:
                QMessageBox.warning(
                    self.view,
                    "Gagal",
                    "Data barang gagal diperbarui"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Stok minimum harus berupa angka"
            )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e),
                traceback.print_exc() 
            )

    # =========================
    # HAPUS BARANG
    # =========================
    def hapus_barang(self):

        id_barang = self.view.selected_id_barang

        if id_barang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih barang yang ingin dihapus"
            )
            return

        konfirmasi = QMessageBox.question(
            self.view,
            "Konfirmasi Hapus",
            "Apakah kamu yakin ingin menghapus barang ini?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi != QMessageBox.Yes:
            return

        try:
            berhasil = self.model.hapusBarang(id_barang)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Berhasil",
                    "Barang berhasil dihapus"
                )

                self.kosongkan_form()
                self.load_data()

            else:
                QMessageBox.warning(
                    self.view,
                    "Gagal",
                    "Barang gagal dihapus"
                )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e),
                traceback.print_exc() 
            )

    # =========================
    # KOSONGKAN FORM
    # =========================
    def kosongkan_form(self):

        self.view.nama_barang.clear()
        self.view.stok_min.clear()

        self.view.selected_id_barang = None
        self.view.selected_id_kategori = None

        self.view.tabel.clearSelection()
