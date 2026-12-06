from database.database import koneksi


class StokModel:
    def ambil_semua_stok(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT 
                    b.id_barang, 
                    b.id_kategori,
                    b.nama_barang, 
                    b.stok, 
                    b.satuan, 
                    b.stok_minimum,
                    k.nama_kategori
                FROM barang b
                LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
            """
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambah_barang(self, nama_barang, id_kategori, stok, satuan, stok_minimum=0):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO barang (id_kategori, nama_barang, satuan, stok, stok_minimum)
                VALUES (%s, %s, %s, %s, %s)
            """
            values = (id_kategori, nama_barang, satuan, stok, stok_minimum)
            cursor.execute(query, values)
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def ubah_stok(self, id_barang, jumlah_stok_baru):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "UPDATE barang SET stok = %s WHERE id_barang = %s"
            cursor.execute(query, (jumlah_stok_baru, id_barang))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def hapus_barang(self, id_barang):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "DELETE FROM barang WHERE id_barang = %s"
            cursor.execute(query, (id_barang,))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()