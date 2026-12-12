from database.database import koneksi
from models.getuser import LoginModel


class getIn:
    def __init__(self,id_user):
        self.id_user = id_user

    def ambil_sokIn(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT * FROM barang_masuk"
            cursor.execute(query)

            hasil = cursor.fetchall()

            return hasil

        except Exception as e:
            print(f"Error mengambil barang masuk: {e}")
            return []

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambah_barang_masuk(self,id_supplier,tanggal,id_barang,keterangan,jumlah):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO barang_masuk
                (id_supplier,id_user,tanggal,id_barang,keterangan,jumlah)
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
            db.commit()

            return cursor.rowcount > 0

        except Exception as e:
            if db is not None and db.is_connected():
                db.rollback()

            print(f"Error menambahkan barang: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()