
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox
import traceback

from models.getGudang import getGudang


class BarangController:

    def __init__(self, view, model, main_controller):

        self.view = view
        self.model = model
        self.main_controller = main_controller

        self.getGudang = getGudang()

        # Menghubungkan tombol
        self.view.btn_simpan.clicked.connect(self.tambah_barang)
        self.view.btn_edit.clicked.connect(self.edit_barang)
        self.view.btn_hapus.clicked.connect(self.hapus_barang)

        # Memuat data
        self.load_data()
        self.muat_data_dropdown()

    # =========================
    # TAMBAH BARANG
    # =========================
    
    def tambah_barang(self):

        # Mengambil data dari View
        kd_brg = self.view.kode_barang.text().strip().upper()
        kategori = self.view.kategori.currentText()
        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_string = "0"
        stokMin_string = self.view.stok_min.text().strip()

        id_gudang = self.view.gudang.currentData()

        # Validasi kode barang
        if not kd_brg:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Kode barang harus diisi"
            )
            return

        # Validasi gudang
        if id_gudang is None:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih gudang terlebih dahulu"
            )
            return

        # Validasi input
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

            # Mengirim data ke Model
            insert_barang = self.model.tambahBarang(
                kd_brg,
                kategori,
                nama,
                satuan,
                stok,
                stokMin,
                id_gudang
            )

            if insert_barang:

                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Barang berhasil ditambahkan beserta QR Code"
                )

                self.kosongkan_form()
                self.load_data()

                # Update dashboard
                self.main_controller.controller_dashboard.update_dashboard()

            else:

                QMessageBox.warning(
                    self.view,
                    "Informasi",
                    "Barang gagal ditambahkan. Periksa kode barang apakah sudah digunakan."
                )

        except ValueError:

            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Stok minimum harus berupa angka"
            )

        except Exception as e:

            traceback.print_exc()

            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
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

            traceback.print_exc()

            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data barang: {e}"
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
        kd_brg = self.view.kode_barang.text().strip().upper()

        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_min_string = self.view.stok_min.text().strip()

        # Mengambil ID gudang, bukan nama gudang
        id_gudang = self.view.gudang.currentData()

        if not nama or not stok_min_string:

            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkapi semua input terlebih dahulu"
            )
            return

        if id_gudang is None:

            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih gudang terlebih dahulu"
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
                kd_brg,
                nama,
                satuan,
                stok_min,
                id_gudang
            )

            if berhasil:

                QMessageBox.information(
                    self.view,
                    "Berhasil",
                    "Data barang berhasil diperbarui"
                )

                self.kosongkan_form()
                self.load_data()

                # Update dashboard
                self.main_controller.controller_dashboard.update_dashboard()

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

            traceback.print_exc()

            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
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

                # Update dashboard
                self.main_controller.controller_dashboard.update_dashboard()

            else:

                QMessageBox.warning(
                    self.view,
                    "Gagal",
                    "Barang gagal dihapus"
                )

        except Exception as e:

            traceback.print_exc()

            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    # =========================
    # DROPDOWN GUDANG
    # =========================
    def muat_data_dropdown(self):

        try:

            # Mencegah data dropdown bertambah berulang
            self.view.gudang.clear()

            data_gudang = self.getGudang.ambil_gudang_barang()

            for row in data_gudang:

                self.view.gudang.addItem(
                    str(row["nama"]),
                    row["id_gd"]
                )

            self.view.gudang.setCurrentIndex(-1)

        except Exception as e:

            traceback.print_exc()

            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat dropdown gudang: {e}"
            )

    # =========================
    # KOSONGKAN FORM
    # =========================

    def kosongkan_form(self):

        self.view.kode_barang.clear()
        self.view.nama_barang.clear()
        self.view.stok_min.clear()

        self.view.selected_id_barang = None
        self.view.selected_id_kategori = None

        self.view.gudang.setCurrentIndex(-1)

        # Menghilangkan pilihan pada tabel
        self.view.tabel.clearSelection()

        # Mengosongkan preview QR Code
        self.view.tampilkan_qrcode(None, None)
