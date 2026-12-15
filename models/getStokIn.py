from database.database import koneksi
import traceback


class getIn:
    def __init__(self, id_user):
        self.id_user = id_user

    def ambil_stokIn(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    bm.id_masuk,
                    s.nama_supplier,
                    u.username,
                    bm.tanggal,
                    b.nama_barang,
                    bm.keterangan,
                    bm.jumlah
                FROM barang_masuk bm
                JOIN supplier s
                    ON bm.id_supplier = s.id_supplier
                JOIN users u
                    ON bm.id_user = u.id_user
                JOIN barang b
                    ON bm.id_barang = b.id_barang
                ORDER BY bm.id_masuk DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print(f"Error mengambil barang masuk: {e}")
            traceback.print_exc()
            return []

        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()

    def tambah_barang_masuk(self, id_supplier, tanggal, id_barang, keterangan, jumlah):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO barang_masuk
                (id_supplier, id_user, tanggal, id_barang, keterangan, jumlah)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            data = (
                id_supplier,
                self.id_user,
                tanggal,
                id_barang,
                keterangan,
                jumlah
            )

            cursor.execute(query, data)

            if cursor.rowcount == 0:
                raise Exception("Gagal menyimpan barang masuk!")

            query_stok = """
                UPDATE barang
                SET stok = stok + %s
                WHERE id_barang = %s
            """

            cursor.execute(query_stok, (jumlah, id_barang))

            if cursor.rowcount == 0:
                raise Exception("Stok barang gagal diperbarui!")

            db.commit()
            return True

        except Exception as e:
            print(f"Error menambahkan barang: {e}")
            traceback.print_exc()

            if db is not None and db.is_connected():
                db.rollback()

            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()