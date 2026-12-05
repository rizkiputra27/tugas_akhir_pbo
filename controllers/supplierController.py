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

                item_id = QTableWidgetItem(str(supplier["id_supplier"]))
                item_nama = QTableWidgetItem(str(supplier["nama_supplier"]))

                # Cegah edit langsung di sel tabel jika diinginkan
                item_id.setFlags(item_id.flags() & ~Qt.ItemIsEditable)
                item_nama.setFlags(item_nama.flags() & ~Qt.ItemIsEditable)

                self.view.table_supplier.setItem(row_idx, 0, item_id)
                self.view.table_supplier.setItem(row_idx, 1, item_nama)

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

            if item_id is not None:
                self.selected_id = item_id.text().strip()

            if item_nama is not None:
                self.view.input_nama_supplier.setText(item_nama.text().strip())

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def tambah_supplier(self):
        nama_supplier = self.view.input_nama_supplier.text().strip()

        if not nama_supplier:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Nama supplier harus diisi!"
            )
            return

        try:
            berhasil = self.model.tambah_supplier(nama_supplier)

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

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )

    def edit_supplier(self):
        nama_supplier = self.view.input_nama_supplier.text().strip()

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
            berhasil = self.model.edit_supplier(self.selected_id, nama_supplier)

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
        self.view.table_supplier.clearSelection()