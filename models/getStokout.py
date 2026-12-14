from database.database import koneksi


class getOut:
    def __init__(self, id_user):
        self.id_user = id_user

    def ambil_stokOut(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    bk.id_keluar,
                    u.username,
                    bk.tanggal,
                    b.nama_barang,
                    g.nama,
                    bk.jumlah,
                    bk.tujuan,
                    bk.keterangan
                FROM barang_keluar bk
                JOIN users u
                    ON bk.id_user = u.id_user
                JOIN barang b
                    ON bk.id_barang = b.id_barang
                JOIN gudang g
                    ON bk.id_gd = g.id_gd
                ORDER BY bk.id_keluar DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print(f"Error mengambil barang keluar: {e}")
            return []

        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()


    def tambah_barang_keluar(self, tanggal, id_barang, id_gd, jumlah, tujuan, keterangan):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            # Mengecek stok barang
            query_stok = """
                SELECT stok
                FROM barang
                WHERE id_barang = %s
                FOR UPDATE
            """

            cursor.execute(query_stok, (id_barang,))
            data = cursor.fetchone()

            if data is None:
                raise Exception("Barang tidak ditemukan!")

            if jumlah <= 0:
                raise Exception("Jumlah harus lebih dari 0!")

            if jumlah > data["stok"]:
                raise Exception("Stok barang tidak mencukupi!")

            # Menyimpan barang keluar
            query = """
                INSERT INTO barang_keluar
                (id_user, tanggal, id_barang, id_gd, jumlah, tujuan, keterangan)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            data = (
                self.id_user,
                tanggal,
                id_barang,
                id_gd,
                jumlah,
                tujuan,
                keterangan
            )

            cursor.execute(query, data)

            # Mengurangi stok barang
            query_stok = """
                UPDATE barang
                SET stok = stok - %s
                WHERE id_barang = %s
            """

            cursor.execute(query_stok, (jumlah, id_barang))

            db.commit()

            return True

        except Exception as e:
            if db is not None and db.is_connected():
                db.rollback()

            print(f"Error menambahkan barang keluar: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()