from database.database import koneksi

class getGudang:
    def ambil_gudang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT * FROM gudang"
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil
        except Exception as e:
            print(e)
            return []
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambahGudang(self, nama, alamat, status):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
            INSERT INTO gudang (nama, alamat, status)
            VALUES (%s, %s, %s)
            """
            data = (nama, alamat, status)
            cursor.execute(query, data)
            db.commit()

            return cursor.rowcount > 0
        except Exception as e:
            print(e)
            return False
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()
