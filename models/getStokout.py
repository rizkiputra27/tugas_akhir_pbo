from database.database import koneksi
from models.getuser import LoginModel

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
                    dk.jumlah
                FROM barang_keluar bk
                JOIN users u
                    ON bk.id_user = u.id_user
                JOIN detail_keluar dk
                    ON bk.id_keluar = dk.id_keluar
                JOIN barang b
                    ON dk.id_barang = b.id_barang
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

    def tambah_barang_keluar(self, tanggal, id_barang, jumlah):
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
            data_barang = cursor.fetchone()

            if data_barang is None:
                db.rollback()
                return False

            stok_sekarang = data_barang["stok"]

            if jumlah <= 0 or jumlah > stok_sekarang:
                db.rollback()
                return False

            # Menyimpan transaksi barang keluar
            query = """
                INSERT INTO barang_keluar
                (id_user, tanggal)
                VALUES (%s, %s)
            """

            data = (
                self.id_user,
                tanggal
            )

            cursor.execute(query, data)

            id_keluar = cursor.lastrowid

            # Menyimpan detail barang keluar
            query_detail = """
                INSERT INTO detail_keluar
                (id_keluar, id_barang, jumlah)
                VALUES (%s, %s, %s)
            """

            data_detail = (
                id_keluar,
                id_barang,
                jumlah
            )

            cursor.execute(query_detail, data_detail)

            # Mengurangi stok barang
            query_update = """
                UPDATE barang
                SET stok = stok - %s
                WHERE id_barang = %s
            """

            cursor.execute(
                query_update,
                (jumlah, id_barang)
            )

            db.commit()

            return cursor.rowcount > 0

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