from database.database import koneksi

class getBarang:
    def ambil_barang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "select * from barang"
            cursor.execute(query)

            hasil = cursor.fetchall()

            return hasil
        except Exception as e:
            return str(e)
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambahBarang(self,kategori,nama,satuan,stok,stok_minimum):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
            insert into barang(id_kategori,nama_barang,satuan,stok,stok_minimum)
            values (%s,%s,%s,%s,%s)
            """
            data = kategori,nama,satuan,stok,stok_minimum
            cursor.execute(query,data)
            db.commit()

            return cursor.rowcount > 0

        except Exception as e:
            return e

        finally:
            if cursor is not None:
                cursor.close()
            if db is not None and db.is_connected():
                db.close()