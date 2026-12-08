from database.database import koneksi


class SupplierModel:
    @staticmethod
    def _normalisasi_telp(no_telp):
        if no_telp is None:
            return None
        teks = str(no_telp).strip()
        if teks == "":
            return None
        return teks

    @staticmethod
    def _normalisasi_alamat(alamat):
        if alamat is None:
            return ""
        return str(alamat).strip()

    def get_all(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT id_supplier, nama_supplier, no_telp, alamat
                FROM supplier
                ORDER BY id_supplier ASC
            """
            cursor.execute(query)

            return cursor.fetchall()

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def get_by_id(self, id_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT id_supplier, nama_supplier, no_telp, alamat
                FROM supplier
                WHERE id_supplier = %s
            """
            cursor.execute(query, (id_supplier,))

            return cursor.fetchone()

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambah_supplier(self, nama_supplier, no_telp="", alamat=""):
        db = koneksi()
        cursor = None

        nama_val = "" if nama_supplier is None else str(nama_supplier).strip()
        telp_val = self._normalisasi_telp(no_telp)
        alamat_val = self._normalisasi_alamat(alamat)

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO supplier (nama_supplier, no_telp, alamat)
                VALUES (%s, %s, %s)
            """
            cursor.execute(query, (nama_val, telp_val, alamat_val))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def edit_supplier(self, id_supplier, nama_supplier, no_telp="", alamat=""):
        db = koneksi()
        cursor = None

        nama_val = "" if nama_supplier is None else str(nama_supplier).strip()
        telp_val = self._normalisasi_telp(no_telp)
        alamat_val = self._normalisasi_alamat(alamat)

        try:
            cursor = db.cursor()

            query = """
                UPDATE supplier
                SET nama_supplier = %s, no_telp = %s, alamat = %s
                WHERE id_supplier = %s
            """
            cursor.execute(query, (nama_val, telp_val, alamat_val, id_supplier))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def hapus_supplier(self, id_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "DELETE FROM supplier WHERE id_supplier = %s"
            cursor.execute(query, (id_supplier,))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()