from models.stok import StokTabelBarangModel as StokModel


class StokController:
    """Controller khusus untuk menampilkan data tabel barang dan aksi pencarian."""

    def __init__(self, view=None, model=None):
        self.view = view
        self.model = model if model is not None else StokModel()
        self._terhubung = False
        self._hubungkan_view()

    def _hubungkan_view(self):
        """Menghubungkan sinyal tombol cari / input enter jika tersedia di view."""
        if self.view is None or self._terhubung:
            return

        for nama_btn in ("btn_cari", "tombol_cari", "btn_search"):
            btn = getattr(self.view, nama_btn, None)
            if btn is not None and hasattr(btn, "clicked"):
                btn.clicked.connect(self._on_cari_diklik)
                break

        for nama_input in ("input_cari", "txt_cari", "line_cari", "search_input"):
            inp = getattr(self.view, nama_input, None)
            if inp is not None and hasattr(inp, "returnPressed"):
                inp.returnPressed.connect(self._on_cari_diklik)
                break

        self._terhubung = True

    def _ambil_keyword_view(self):
        if self.view is None:
            return ""
        for nama_input in ("input_cari", "txt_cari", "line_cari", "search_input"):
            inp = getattr(self.view, nama_input, None)
            if inp is not None and hasattr(inp, "text"):
                return inp.text()
        return ""

    def _on_cari_diklik(self):
        self.cari_barang(self._ambil_keyword_view())

    def tampilkan_tabel(self):
        """Mengambil seluruh data barang untuk ditampilkan awal pada tabel."""
        try:
            rows = self.model.get_all()
            if not isinstance(rows, list):
                rows = []
            if self.view is not None and hasattr(self.view, "muat_tabel"):
                self.view.muat_tabel(rows)
            return rows
        except Exception as e:
            print(f"Error menampilkan tabel stok: {e}")
            return []

    def muat_data_stok(self):
        """Alias agar kompatibel jika MainController memanggil muat_data_stok()."""
        return self.tampilkan_tabel()

    def load_data(self):
        """Alias agar kompatibel jika MainController memanggil load_data()."""
        return self.tampilkan_tabel()

    def cari_barang(self, keyword=""):
        """Menangani aksi klik tombol cari berdasarkan kata kunci."""
        try:
            rows = self.model.cari_barang(keyword)
            if not isinstance(rows, list):
                rows = []
            if self.view is not None and hasattr(self.view, "muat_tabel"):
                self.view.muat_tabel(rows)
            return rows
        except Exception as e:
            print(f"Error mencari barang: {e}")
            return []

    def ambil_detail_barang(self, id_barang):
        """Mengambil satu baris data barang berdasarkan id_barang."""
        return self.model.get_by_id(id_barang)