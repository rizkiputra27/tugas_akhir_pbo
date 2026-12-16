
try:
    from models.getBarang import getBarang
except ModuleNotFoundError:
    from tugas_akhir_pbo.models.getBarang import getBarang


class StokTabelBarangModel:
    """Model untuk tabel barang dan pencarian."""

    def __init__(self, barang_provider=None):
        self.barang_provider = (
            barang_provider
            if barang_provider is not None
            else getBarang()
        )

    @staticmethod
    def _normalisasi_teks(nilai, default=""):
        if nilai is None:
            return default
        return str(nilai).strip()

    # Mengambil seluruh data barang
    def get_all(self):

        try:
            hasil = self.barang_provider.ambil_barang()

        except Exception as e:
            print(f"Error mengambil data barang: {e}")
            return []

        if isinstance(hasil, list):
            return [
                row for row in hasil
                if isinstance(row, dict)
            ]

        return []

    # Mengambil barang berdasarkan ID
    def get_by_id(self, id_barang):

        if id_barang is None:
            return None

        target_id = self._normalisasi_teks(id_barang)

        for row in self.get_all():

            if self._normalisasi_teks(
                row.get("id_barang")
            ) == target_id:

                return row

        return None

    # Pencarian barang
    def cari_barang(self, keyword=""):

        kata_kunci = self._normalisasi_teks(
            keyword
        ).lower()

        data_barang = self.get_all()

        if kata_kunci == "":
            return data_barang

        # Kolom yang dapat dicari
        kolom_cari = (
            "id_barang",
            "kode_barang",
            "id_kategori",
            "nama_barang",
            "nama_gudang",
            "satuan",
            "stok",
            "stok_minimum",
        )

        hasil_filter = []

        for row in data_barang:

            if any(
                kata_kunci in str(row.get(kol) or "").lower()
                for kol in kolom_cari
            ):

                hasil_filter.append(row)

        return hasil_filter


# Alias untuk MainController
StokModel = StokTabelBarangModel
