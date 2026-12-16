
from PyQt5.QtWidgets import QTableWidgetItem
from datetime import date, timedelta


class DashboardController:

    def __init__(self, view, model):

        self.view = view
        self.model = model

        self.muat_dashboard()

    # Memuat seluruh dashboard
    def muat_dashboard(self):

        self.muat_ringkasan()
        self.muat_data_stok()
        self.muat_grafik()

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

    # Mengisi grafik barang masuk dan keluar
    def muat_grafik(self):

        data = self.model.ambil_grafik_transaksi()

        # Membuat daftar 7 tanggal terakhir
        daftar_tanggal = [
            date.today() - timedelta(days=i)
            for i in range(6, -1, -1)
        ]

        # Nilai awal setiap tanggal adalah 0
        data_masuk = {tanggal: 0 for tanggal in daftar_tanggal}
        data_keluar = {tanggal: 0 for tanggal in daftar_tanggal}

        # Memasukkan hasil query ke dictionary
        for item in data:

            tanggal = item["tanggal"]
            jenis = item["jenis"]
            total = int(item["total"] or 0)

            if jenis == "Masuk" and tanggal in data_masuk:
                data_masuk[tanggal] = total

            elif jenis == "Keluar" and tanggal in data_keluar:
                data_keluar[tanggal] = total

        # Menyiapkan data untuk grafik
        label_tanggal = [
            tanggal.strftime("%d/%m")
            for tanggal in daftar_tanggal
        ]

        jumlah_masuk = [
            data_masuk[tanggal]
            for tanggal in daftar_tanggal
        ]

        jumlah_keluar = [
            data_keluar[tanggal]
            for tanggal in daftar_tanggal
        ]

        # Mengirim data ke View
        self.view.gambar_grafik(
            label_tanggal,
            jumlah_masuk,
            jumlah_keluar
        )



