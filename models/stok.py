try:
    from models.getBarang import getBarang
except ModuleNotFoundError:
    from tugas_akhir_pbo.models.getBarang import getBarang


class StokTabelBarangModel:
    """Model khusus untuk menampilkan tabel barang dan pencarian dengan sumber data getBarang."""

    def __init__(self, barang_provider=None):
        self.barang_provider = barang_provider if barang_provider is not None else getBarang()

    @staticmethod
    def _normalisasi_teks(nilai, default=""):
        if nilai is None:
            return default
        return str(nilai).strip()

    def get_all(self):
        """Mengambil seluruh data barang melalui getBarang.ambil_barang()."""
        try:
            hasil = self.barang_provider.ambil_barang()
        except Exception as e:
            print(f"Error mengambil data barang di StokTabelBarangModel: {e}")
            return []

        if isinstance(hasil, list):
            return [row for row in hasil if isinstance(row, dict)]
        return []

    def get_by_id(self, id_barang):
        """Mengambil satu data barang berdasarkan id_barang dari hasil ambil_barang()."""
        if id_barang is None:
            return None

        target_id = self._normalisasi_teks(id_barang)
        for row in self.get_all():
            if self._normalisasi_teks(row.get("id_barang")) == target_id:
                return row
        return None

    def cari_barang(self, keyword=""):
        """
        Mencari barang berdasarkan id_barang, id_kategori, nama_barang, satuan,
        stok, atau stok_minimum dari data yang diambil lewat getBarang.ambil_barang().
        Jika keyword kosong, mengembalikan seluruh data barang.
        """
        kata_kunci = self._normalisasi_teks(keyword).lower()
        data_barang = self.get_all()

        if kata_kunci == "":
            return data_barang

        kolom_cari = (
            "id_barang",
            "id_kategori",
            "nama_barang",
            "Gudang",
            "satuan",
            "stok",
            "stok_minimum",
        )

        hasil_filter = []
        for row in data_barang:
            if any(kata_kunci in str(row.get(kol) or "").lower() for kol in kolom_cari):
                hasil_filter.append(row)

        return hasil_filter


# Alias agar `from models.stok import StokModel` di main_controller.py berhasil
StokModel = StokTabelBarangModel