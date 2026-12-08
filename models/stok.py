from database.database import koneksi


class StokModel:
    @staticmethod
    def _normalisasi_teks(nilai, default=""):
        if nilai is None:
            return default
        return str(nilai).strip()

    @staticmethod
    def _normalisasi_teks_opsional(nilai):
        if nilai is None:
            return None
        teks = str(nilai).strip()
        if teks == "":
            return None
        return teks

    @staticmethod
    def _normalisasi_int(nilai, default=0, minimal=None):
        if nilai is None or str(nilai).strip() == "":
            hasil = default
        else:
            hasil = int(nilai)
        if minimal is not None and hasil < minimal:
            raise ValueError(f"Nilai tidak boleh kurang dari {minimal}")
        return hasil

    @staticmethod
    def _normalisasi_float(nilai, default=0.0, minimal=None):
        if nilai is None or str(nilai).strip() == "":
            hasil = float(default)
        else:
            hasil = float(nilai)
        if minimal is not None and hasil < minimal:
            raise ValueError(f"Nilai tidak boleh kurang dari {minimal}")
        return hasil

    def get_all(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    s.id_stok,
                    s.kode_stok,
                    s.nama_stok,
                    s.jumlah_stok,
                    s.satuan,
                    s.harga_beli,
                    s.harga_jual,
                    s.id_supplier,
                    sp.nama_supplier
                FROM stok s
                LEFT JOIN supplier sp ON s.id_supplier = sp.id_supplier
                ORDER BY s.id_stok ASC
            """
            cursor.execute(query)

            return cursor.fetchall()

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def get_by_id(self, id_stok):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    s.id_stok,
                    s.kode_stok,
                    s.nama_stok,
                    s.jumlah_stok,
                    s.satuan,
                    s.harga_beli,
                    s.harga_jual,
                    s.id_supplier,
                    sp.nama_supplier
                FROM stok s
                LEFT JOIN supplier sp ON s.id_supplier = sp.id_supplier
                WHERE s.id_stok = %s
            """
            cursor.execute(query, (id_stok,))

            return cursor.fetchone()

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambah_stok(
        self,
        kode_stok,
        nama_stok,
        jumlah_stok=0,
        satuan="pcs",
        harga_beli=0,
        harga_jual=0,
        id_supplier=None,
    ):
        db = koneksi()
        cursor = None

        kode_val = self._normalisasi_teks(kode_stok)
        nama_val = self._normalisasi_teks(nama_stok)
        jumlah_val = self._normalisasi_int(jumlah_stok, default=0, minimal=0)
        satuan_val = self._normalisasi_teks(satuan, default="pcs") or "pcs"
        beli_val = self._normalisasi_float(harga_beli, default=0.0, minimal=0.0)
        jual_val = self._normalisasi_float(harga_jual, default=0.0, minimal=0.0)
        supplier_val = None if id_supplier in (None, "") else int(id_supplier)

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO stok (
                    kode_stok,
                    nama_stok,
                    jumlah_stok,
                    satuan,
                    harga_beli,
                    harga_jual,
                    id_supplier
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(
                query,
                (
                    kode_val,
                    nama_val,
                    jumlah_val,
                    satuan_val,
                    beli_val,
                    jual_val,
                    supplier_val,
                ),
            )
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def edit_stok(
        self,
        id_stok,
        kode_stok,
        nama_stok,
        jumlah_stok=0,
        satuan="pcs",
        harga_beli=0,
        harga_jual=0,
        id_supplier=None,
    ):
        db = koneksi()
        cursor = None

        kode_val = self._normalisasi_teks(kode_stok)
        nama_val = self._normalisasi_teks(nama_stok)
        jumlah_val = self._normalisasi_int(jumlah_stok, default=0, minimal=0)
        satuan_val = self._normalisasi_teks(satuan, default="pcs") or "pcs"
        beli_val = self._normalisasi_float(harga_beli, default=0.0, minimal=0.0)
        jual_val = self._normalisasi_float(harga_jual, default=0.0, minimal=0.0)
        supplier_val = None if id_supplier in (None, "") else int(id_supplier)

        try:
            cursor = db.cursor()

            query = """
                UPDATE stok
                SET
                    kode_stok = %s,
                    nama_stok = %s,
                    jumlah_stok = %s,
                    satuan = %s,
                    harga_beli = %s,
                    harga_jual = %s,
                    id_supplier = %s
                WHERE id_stok = %s
            """
            cursor.execute(
                query,
                (
                    kode_val,
                    nama_val,
                    jumlah_val,
                    satuan_val,
                    beli_val,
                    jual_val,
                    supplier_val,
                    id_stok,
                ),
            )
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def sesuaikan_stok(self, id_stok, selisih):
        """Menambah (selisih > 0) atau mengurangi (selisih < 0) jumlah stok secara aman."""
        db = koneksi()
        cursor = None

        selisih_val = self._normalisasi_int(selisih, default=0)

        try:
            cursor = db.cursor()

            query = """
                UPDATE stok
                SET jumlah_stok = jumlah_stok + %s
                WHERE id_stok = %s
                  AND (jumlah_stok + %s) >= 0
            """
            cursor.execute(query, (selisih_val, id_stok, selisih_val))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def hapus_stok(self, id_stok):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "DELETE FROM stok WHERE id_stok = %s"
            cursor.execute(query, (id_stok,))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()