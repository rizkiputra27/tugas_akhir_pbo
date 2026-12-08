from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox, QTableWidgetItem


class SupplierController:
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.selected_id = None

        # Hubungkan signal tombol di view ke method controller
        self.view.btn_tambah.clicked.connect(self.tambah_supplier)
        self.view.btn_edit.clicked.connect(self.edit_supplier)
        self.view.btn_hapus.clicked.connect(self.hapus_supplier)
        self.view.btn_reset.clicked.connect(self.reset_form)
        self.view.table_supplier.cellClicked.connect(self.pilih_baris)

        # Muat data awal saat halaman/view dibuka
        self.load_data()

    def load_data(self):
        try:
            suppliers = self.model.get_all()
            self.view.table_supplier.setRowCount(0)

            for row_idx, supplier in enumerate(suppliers):
                self.view.table_supplier.insertRow(row_idx)

                telp_val = supplier.get("no_telp")
                alamat_val = supplier.get("alamat")

                item_id = QTableWidgetItem(str(supplier.get("id_supplier", "")))
                item_nama = QTableWidgetItem(str(supplier.get("nama_supplier", "")))
                item_telp = QTableWidgetItem("" if telp_val is None else str(telp_val))
                item_alamat = QTableWidgetItem("" if alamat_val is None else str(alamat_val))

                # Cegah edit langsung di sel tabel
                for item in (item_id, item_nama, item_telp, item_alamat):
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)

                self.view.table_supplier.setItem(row_idx, 0, item_id)
                self.view.table_supplier.setItem(row_idx, 1, item_nama)
                self.view.table_supplier.setItem(row_idx, 2, item_telp)
                self.view.table_supplier.setItem(row_idx, 3, item_alamat)

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                f"Gagal memuat data supplier:\n{str(e)}"
            )

    def pilih_baris(self, row, column):
        try:
            item_id = self.view.table_supplier.item(row, 0)
            item_nama = self.view.table_supplier.item(row, 1)
            item_telp = self.view.table_supplier.item(row, 2)
            item_alamat = self.view.table_supplier.item(row, 3)

            self.selected_id = item_id.text().strip() if item_id is not None else None
            self.view.input_nama_supplier.setText(
                item_nama.text().strip() if item_nama is not None else ""
            )
            self.view.no_telp.setText(
                item_telp.text().strip() if item_telp is not None else ""
            )
            self.view.alamat.setText(
                item_alamat.text().strip() if item_alamat is not None else ""
            )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def _ambil_input_form(self):
        nama_supplier = self.view.input_nama_supplier.text().strip()
        no_telp = self.view.no_telp.text().strip()
        alamat = self.view.alamat.text().strip()
        return nama_supplier, no_telp, alamat

    def tambah_supplier(self):
        nama_supplier, no_telp, alamat = self._ambil_input_form()

        if not nama_supplier:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama supplier harus diisi!"
            )
            return

        try:
            berhasil = self.model.tambah_supplier(nama_supplier, no_telp, alamat)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data supplier berhasil ditambahkan!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data supplier gagal ditambahkan!"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nomor telepon harus berupa angka!"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def edit_supplier(self):
        nama_supplier, no_telp, alamat = self._ambil_input_form()

        if not self.selected_id:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih data supplier pada tabel terlebih dahulu!"
            )
            return

        if not nama_supplier:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama supplier harus diisi!"
            )
            return

        try:
            berhasil = self.model.edit_supplier(
                self.selected_id, nama_supplier, no_telp, alamat
            )

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data supplier berhasil diperbarui!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data supplier gagal diperbarui!"
                )

        except ValueError:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nomor telepon harus berupa angka!"
            )
        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def hapus_supplier(self):
        if not self.selected_id:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Pilih data supplier pada tabel terlebih dahulu!"
            )
            return

        konfirmasi = QMessageBox.question(
            self.view,
            "Konfirmasi",
            f"Yakin ingin menghapus supplier dengan ID {self.selected_id}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi != QMessageBox.Yes:
            return

        try:
            berhasil = self.model.hapus_supplier(self.selected_id)

            if berhasil:
                QMessageBox.information(
                    self.view,
                    "Informasi",
                    "Data supplier berhasil dihapus!"
                )
                self.reset_form()
                self.load_data()
            else:
                QMessageBox.warning(
                    self.view,
                    "Peringatan",
                    "Data supplier gagal dihapus!"
                )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def reset_form(self):
        self.selected_id = None
        self.view.input_nama_supplier.clear()
        self.view.no_telp.clear()
        self.view.alamat.clear()
        self.view.table_supplier.clearSelection()