from PyQt5.QtWidgets import QMessageBox, QTableWidgetItem


class StokController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        if hasattr(self.view, "btn_tambah"):
            self.view.btn_tambah.clicked.connect(self.tambah_barang)
        if hasattr(self.view, "btn_ubah_stok"):
            self.view.btn_ubah_stok.clicked.connect(self.ubah_stok)
        if hasattr(self.view, "btn_hapus"):
            self.view.btn_hapus.clicked.connect(self.hapus_barang)
        if hasattr(self.view, "btn_refresh"):
            self.view.btn_refresh.clicked.connect(self.muat_data_stok)

        self.muat_data_stok()

    def muat_data_stok(self):
        try:
            data_stok = self.model.ambil_semua_stok()
            tabel = self.view.tabel_stok
            tabel.setRowCount(0)

            for row_idx, item in enumerate(data_stok):
                tabel.insertRow(row_idx)
                tabel.setItem(row_idx, 0, QTableWidgetItem(str(item.get("id_barang", ""))))
                tabel.setItem(row_idx, 1, QTableWidgetItem(str(item.get("nama_barang", ""))))
                tabel.setItem(row_idx, 2, QTableWidgetItem(str(item.get("stok", 0))))
                tabel.setItem(row_idx, 3, QTableWidgetItem(str(item.get("satuan", ""))))
                tabel.setItem(row_idx, 4, QTableWidgetItem(str(item.get("nama_kategori") or "-")))
                tabel.setItem(row_idx, 5, QTableWidgetItem(str(item.get("stok_minimum", 0))))

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data stok: {str(e)}"
            )

    def tambah_barang(self):
        nama_barang = self.view.input_nama_barang.text().strip()
        satuan = self.view.input_satuan.text().strip()
        stok_teks = self.view.input_stok.text().strip()
        # id_kategori = self.view.combo_kategori.currentData()

        stok_min_teks = (
            self.view.input_stok_minimum.text().strip()
            if hasattr(self.view, "input_stok_minimum")
            else "0"
        )

        if not nama_barang or not satuan or not stok_teks:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama barang, jumlah stok, dan satuan harus diisi!"
            )
            return

        # if id_kategori is None:
        #     QMessageBox.warning(
        #         self.view,
        #         "Peringatan",
        #         "Pilih kategori barang terlebih dahulu!"
        #     )
        #     return

        try:
            stok = int(stok_teks)
            stok_minimum = int(stok_min_teks) if stok_min_teks else 0

            if stok < 0 or stok_minimum < 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Jumlah stok dan stok minimum tidak boleh kurang dari 0!"
                )
                return

            berhasil = self.model.tambah_barang(
                nama_barang=nama_barang,
                # id_kategori=id_kategori,
                stok=stok,
                satuan=satuan,
                stok_minimum=stok_minimum
            )

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data barang berhasil ditambahkan!"
                )
                self._bersihkan_form()
                self.muat_data_stok()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data barang gagal ditambahkan!"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Jumlah stok dan stok minimum harus berupa angka bulat!"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def ubah_stok(self):
        id_barang = self._ambil_id_barang_terpilih()
        if id_barang is None:
            return

        stok_baru_teks = self.view.input_stok.text().strip()
        if not stok_baru_teks:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Masukkan jumlah stok baru terlebih dahulu!"
            )
            return

        try:
            stok_baru = int(stok_baru_teks)
            if stok_baru < 0:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Jumlah stok tidak boleh kurang dari 0!"
                )
                return

            berhasil = self.model.ubah_stok(id_barang, stok_baru)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Stok barang berhasil diperbarui!"
                )
                self._bersihkan_form()
                self.muat_data_stok()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Stok barang gagal diperbarui!"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Jumlah stok harus berupa angka bulat!"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def hapus_barang(self):
        id_barang = self._ambil_id_barang_terpilih()
        if id_barang is None:
            return

        konfirmasi = QMessageBox.question(
            self.view,
            "Konfirmasi",
            "Apakah Anda yakin ingin menghapus barang ini?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi != QMessageBox.Yes:
            return

        try:
            berhasil = self.model.hapus_barang(id_barang)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Barang berhasil dihapus!"
                )
                self._bersihkan_form()
                self.muat_data_stok()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Barang gagal dihapus!"
                )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def _ambil_id_barang_terpilih(self):
        baris_aktif = self.view.tabel_stok.currentRow()
        if baris_aktif < 0:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih terlebih dahulu data barang pada tabel!"
            )
            return None

        item_id = self.view.tabel_stok.item(baris_aktif, 0)
        if not item_id or not item_id.text().strip():
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "ID barang tidak valid!"
            )
            return None

        return int(item_id.text().strip())

    def _bersihkan_form(self):
        if hasattr(self.view, "input_nama_barang"):
            self.view.input_nama_barang.clear()
        if hasattr(self.view, "input_stok"):
            self.view.input_stok.clear()
        if hasattr(self.view, "input_satuan"):
            self.view.input_satuan.clear()
        if hasattr(self.view, "input_stok_minimum"):
            self.view.input_stok_minimum.clear()
        if hasattr(self.view, "combo_kategori"):
            self.view.combo_kategori.setCurrentIndex(0)