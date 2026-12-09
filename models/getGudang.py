from database.database import koneksi

class getGudang:
    def ambil_gudang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "select * from gudang"
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil
        except Exception as e:
            print(e)
            return str(e)
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambahGudang(self,nama,alamat,status):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionatry = True)

            query = """
            insert into gudang(nama_gd,alamat,status)
            values (%s,%s,%s)
            """
            data = nama,alamat,status
            cursor.execute(query,data)
            db.commit()

            return cursor.rowcount > 0
        except Exception as e:
            print(e)
            return str(e)
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()