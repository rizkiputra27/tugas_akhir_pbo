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