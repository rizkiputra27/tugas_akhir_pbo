
from PyQt5.QtWidgets import QMessageBox


class BarangController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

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
        stok_string = self.view.stok.text().strip()
        stokMin_string = self.view.stok_min.text().strip()

        if not nama or not stok_string or not stokMin_string:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama barang, stok dan stok minimum harus diisi"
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

            if stok <= 0 or stokMin <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok dan stok minimum harus lebih dari 0"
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
                "Stok dan stok minimum harus berupa angka"
            )

        except Exception as e:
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

            print("Data diterima Controller:", data)

            self.view.muat_tabel(data)

            print(
                "Jumlah baris tabel:",
                self.view.tabel.rowCount()
            )

        except Exception as e:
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

        nama = self.view.nama_barang.text().strip()
        satuan = self.view.satuan.currentText()
        stok_string = self.view.stok.text().strip()
        stok_min_string = self.view.stok_min.text().strip()

        if not nama or not stok_string or not stok_min_string:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Lengkapi semua input terlebih dahulu"
            )
            return

        try:
            stok = int(stok_string)
            stok_min = int(stok_min_string)

            if stok <= 0 or stok_min <= 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok dan stok minimum harus lebih dari 0"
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
                stok,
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
                "Stok dan stok minimum harus berupa angka"
            )

        except Exception as e:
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
                str(e)
            )

    # =========================
    # KOSONGKAN FORM
    # =========================
    def kosongkan_form(self):

        self.view.nama_barang.clear()
        self.view.stok.clear()
        self.view.stok_min.clear()

        self.view.selected_id_barang = None
        self.view.selected_id_kategori = None

        self.view.tabel.clearSelection()
