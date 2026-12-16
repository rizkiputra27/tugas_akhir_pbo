
from PyQt5.QtWidgets import QTableWidgetItem
from PyQt5.QtCore import Qt


class DashboardController:

    def __init__(self, view, model):

        self.view = view
        self.model = model

        self.muat_dashboard()

    # Memuat seluruh dashboard
    def muat_dashboard(self):

        self.muat_ringkasan()
        self.muat_data_stok()

    # Memperbarui seluruh dashboard
    def update_dashboard(self):

        self.muat_dashboard()

    # Mengisi kartu informasi
    def muat_ringkasan(self):

        data = self.model.ambil_ringkasan()

        if data is None:
            return

        self.view.nilai_barang.setText(str(data["total_barang"]))
        self.view.nilai_stok.setText(str(data["total_stok"]))
        self.view.nilai_menipis.setText(str(data["stok_menipis"]))
        self.view.nilai_gudang.setText(str(data["total_gudang"]))

    # Mengisi tabel informasi stok
    def muat_data_stok(self):

        data = self.model.ambil_data_stok()

        self.view.tabel_stok.setRowCount(len(data))

        for baris, item in enumerate(data):

            self.view.tabel_stok.setItem(
                baris, 0,
                QTableWidgetItem(str(item["nama_barang"]))
            )

            self.view.tabel_stok.setItem(
                baris, 1,
                QTableWidgetItem(str(item["stok"]))
            )

            self.view.tabel_stok.setItem(
                baris, 2,
                QTableWidgetItem(str(item["satuan"]))
            )

            self.view.tabel_stok.setItem(
                baris, 3,
                QTableWidgetItem(str(item["stok_minimum"]))
            )

            self.view.tabel_stok.setItem(
                baris, 4,
                QTableWidgetItem(str(item["status"]))
            )

        self.view.tabel_stok.resizeRowsToContents()
