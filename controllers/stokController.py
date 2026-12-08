from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QComboBox, QMessageBox, QTableWidgetItem


class StokController:
    def __init__(self, view, model, supplier_model=None):
        self.view = view
        self.model = model
        self.supplier_model = supplier_model
        self.selected_id = None

        # Hubungkan signal tombol dan tabel di view ke method controller
        self.view.btn_tambah.clicked.connect(self.tambah_stok)
        self.view.btn_edit.clicked.connect(self.edit_stok)
        self.view.btn_hapus.clicked.connect(self.hapus_stok)
        self.view.btn_reset.clicked.connect(self.reset_form)
        self.view.table_stok.cellClicked.connect(self.pilih_baris)

        # Muat daftar supplier (jika ada combo_supplier) dan data stok awal
        self.load_supplier_combo()
        self.load_data()

    def load_supplier_combo(self):
        combo = getattr(self.view, "combo_supplier", None)
        if not isinstance(combo, QComboBox):
            return

        try:
            combo.clear()
            combo.addItem("-- Tanpa Supplier --", None)

            if self.supplier_model is not None:
                suppliers = self.supplier_model.get_all()
                for supplier in suppliers:
                    id_sup = supplier.get("id_supplier")
                    nama_sup = supplier.get("nama_supplier", "")
                    combo.addItem(f"{nama_sup} (ID: {id_sup})", id_sup)
        except Exception as e:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                f"Gagal memuat daftar supplier:\n{str(e)}"
            )

    def load_data(self):
        try:
            daftar_stok = self.model.get_all()
            self.view.table_stok.setRowCount(0)

            for row_idx, stok in enumerate(daftar_stok):
                self.view.table_stok.insertRow(row_idx)

                id_val = stok.get("id_stok")
                kode_val = stok.get("kode_stok")
                nama_val = stok.get("nama_stok")
                jumlah_val = stok.get("jumlah_stok")
                satuan_val = stok.get("satuan")
                beli_val = stok.get("harga_beli")
                jual_val = stok.get("harga_jual")
                supplier_val = stok.get("nama_supplier") or stok.get("id_supplier")

                item_id = QTableWidgetItem("" if id_val is None else str(id_val))
                item_kode = QTableWidgetItem("" if kode_val is None else str(kode_val))
                item_nama = QTableWidgetItem("" if nama_val is None else str(nama_val))
                item_jumlah = QTableWidgetItem("" if jumlah_val is None else str(jumlah_val))
                item_satuan = QTableWidgetItem("" if satuan_val is None else str(satuan_val))
                item_beli = QTableWidgetItem("" if beli_val is None else str(beli_val))
                item_jual = QTableWidgetItem("" if jual_val is None else str(jual_val))
                item_supplier = QTableWidgetItem("" if supplier_val is None else str(supplier_val))

                # Simpan id_supplier asli pada UserRole kolom supplier untuk kebutuhan edit
                item_supplier.setData(Qt.UserRole, stok.get("id_supplier"))

                items = (
                    item_id,
                    item_kode,
                    item_nama,
                    item_jumlah,
                    item_satuan,
                    item_beli,
                    item_jual,
                    item_supplier,
                )

                for item in items:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)

                for col_idx, item in enumerate(items):
                    self.view.table_stok.setItem(row_idx, col_idx, item)

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data stok:\n{str(e)}"
            )

    def pilih_baris(self, row, column):
        try:
            item_id = self.view.table_stok.item(row, 0)
            item_kode = self.view.table_stok.item(row, 1)
            item_nama = self.view.table_stok.item(row, 2)
            item_jumlah = self.view.table_stok.item(row, 3)
            item_satuan = self.view.table_stok.item(row, 4)
            item_beli = self.view.table_stok.item(row, 5)
            item_jual = self.view.table_stok.item(row, 6)
            item_supplier = self.view.table_stok.item(row, 7)

            self.selected_id = item_id.text().strip() if item_id is not None else None

            if hasattr(self.view, "input_kode_stok"):
                self.view.input_kode_stok.setText(
                    item_kode.text().strip() if item_kode is not None else ""
                )
            if hasattr(self.view, "input_nama_stok"):
                self.view.input_nama_stok.setText(
                    item_nama.text().strip() if item_nama is not None else ""
                )
            if hasattr(self.view, "input_jumlah_stok"):
                self.view.input_jumlah_stok.setText(
                    item_jumlah.text().strip() if item_jumlah is not None else ""
                )
            if hasattr(self.view, "input_satuan"):
                self.view.input_satuan.setText(
                    item_satuan.text().strip() if item_satuan is not None else ""
                )
            if hasattr(self.view, "input_harga_beli"):
                self.view.input_harga_beli.setText(
                    item_beli.text().strip() if item_beli is not None else ""
                )
            if hasattr(self.view, "input_harga_jual"):
                self.view.input_harga_jual.setText(
                    item_jual.text().strip() if item_jual is not None else ""
                )

            combo = getattr(self.view, "combo_supplier", None)
            if isinstance(combo, QComboBox) and item_supplier is not None:
                id_sup = item_supplier.data(Qt.UserRole)
                idx = combo.findData(id_sup)
                combo.setCurrentIndex(idx if idx >= 0 else 0)

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def _ambil_input_form(self):
        kode_stok = (
            self.view.input_kode_stok.text().strip()
            if hasattr(self.view, "input_kode_stok")
            else ""
        )
        nama_stok = (
            self.view.input_nama_stok.text().strip()
            if hasattr(self.view, "input_nama_stok")
            else ""
        )
        jumlah_stok = (
            self.view.input_jumlah_stok.text().strip()
            if hasattr(self.view, "input_jumlah_stok")
            else "0"
        )
        satuan = (
            self.view.input_satuan.text().strip()
            if hasattr(self.view, "input_satuan")
            else "pcs"
        )
        harga_beli = (
            self.view.input_harga_beli.text().strip()
            if hasattr(self.view, "input_harga_beli")
            else "0"
        )
        harga_jual = (
            self.view.input_harga_jual.text().strip()
            if hasattr(self.view, "input_harga_jual")
            else "0"
        )

        combo = getattr(self.view, "combo_supplier", None)
        id_supplier = combo.currentData() if isinstance(combo, QComboBox) else None

        return (
            kode_stok,
            nama_stok,
            jumlah_stok,
            satuan,
            harga_beli,
            harga_jual,
            id_supplier,
        )

    def _validasi_input(self, kode_stok, nama_stok):
        if not kode_stok:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Kode stok harus diisi!"
            )
            return False

        if not nama_stok:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama stok harus diisi!"
            )
            return False

        return True

    def tambah_stok(self):
        kode_stok, nama_stok, jumlah_stok, satuan, harga_beli, harga_jual, id_supplier = (
            self._ambil_input_form()
        )

        if not self._validasi_input(kode_stok, nama_stok):
            return

        try:
            berhasil = self.model.tambah_stok(
                kode_stok=kode_stok,
                nama_stok=nama_stok,
                jumlah_stok=jumlah_stok,
                satuan=satuan,
                harga_beli=harga_beli,
                harga_jual=harga_jual,
                id_supplier=id_supplier,
            )

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data stok berhasil ditambahkan!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data stok gagal ditambahkan!"
                )

        except ValueError as e:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                f"Input angka tidak valid:\n{str(e)}"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def edit_stok(self):
        if not self.selected_id:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih data stok pada tabel terlebih dahulu!"
            )
            return

        kode_stok, nama_stok, jumlah_stok, satuan, harga_beli, harga_jual, id_supplier = (
            self._ambil_input_form()
        )

        if not self._validasi_input(kode_stok, nama_stok):
            return

        try:
            berhasil = self.model.edit_stok(
                id_stok=self.selected_id,
                kode_stok=kode_stok,
                nama_stok=nama_stok,
                jumlah_stok=jumlah_stok,
                satuan=satuan,
                harga_beli=harga_beli,
                harga_jual=harga_jual,
                id_supplier=id_supplier,
            )

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data stok berhasil diperbarui!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data stok gagal diperbarui!"
                )

        except ValueError as e:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                f"Input angka tidak valid:\n{str(e)}"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def hapus_stok(self):
        if not self.selected_id:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih data stok pada tabel terlebih dahulu!"
            )
            return

        konfirmasi = QMessageBox.question(
            self.view,
            "Konfirmasi",
            f"Yakin ingin menghapus stok dengan ID {self.selected_id}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi != QMessageBox.Yes:
            return

        try:
            berhasil = self.model.hapus_stok(self.selected_id)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data stok berhasil dihapus!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data stok gagal dihapus!"
                )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def reset_form(self):
        self.selected_id = None

        if hasattr(self.view, "input_kode_stok"):
            self.view.input_kode_stok.clear()
        if hasattr(self.view, "input_nama_stok"):
            self.view.input_nama_stok.clear()
        if hasattr(self.view, "input_jumlah_stok"):
            self.view.input_jumlah_stok.clear()
        if hasattr(self.view, "input_satuan"):
            self.view.input_satuan.clear()
        if hasattr(self.view, "input_harga_beli"):
            self.view.input_harga_beli.clear()
        if hasattr(self.view, "input_harga_jual"):
            self.view.input_harga_jual.clear()

        combo = getattr(self.view, "combo_supplier", None)
        if isinstance(combo, QComboBox) and combo.count() > 0:
            combo.setCurrentIndex(0)

        self.view.table_stok.clearSelection()