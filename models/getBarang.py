
from database.database import koneksi
class getBarang:

    def ambil_barang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT * FROM barang"
            cursor.execute(query)

            hasil = cursor.fetchall()

            return hasil

        except Exception as e:
            print(f"Error mengambil barang: {e}")
            return []

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()


    def tambahBarang(self, kategori, nama, satuan, stok, stok_minimum):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                INSERT INTO barang
                (id_kategori, nama_barang, satuan, stok, stok_minimum)
                VALUES (%s, %s, %s, %s, %s)
            """

            data = (
                kategori,
                nama,
                satuan,
                stok,
                stok_minimum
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
    
    def updateBarang(self, id_barang, nama, satuan, stok, stok_minimum):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                UPDATE barang
                SET nama_barang = %s,
                    satuan = %s,
                    stok = %s,
                    stok_minimum = %s
                WHERE id_barang = %s
            """

            data = (
                nama,
                satuan,
                stok,
                stok_minimum,
                id_barang
            )

            cursor.execute(query, data)
            db.commit()

            return cursor.rowcount > 0

        except Exception as e:
            if db is not None and db.is_connected():
                db.rollback()

            print("Error update barang:", e)
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()


    def hapusBarang(self, id_barang):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = """
                DELETE FROM barang
                WHERE id_barang = %s
            """

            cursor.execute(query, (id_barang,))
            db.commit()

            return cursor.rowcount > 0

        except Exception as e:
            if db is not None and db.is_connected():
                db.rollback()

            print("Error hapus barang:", e)
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()
