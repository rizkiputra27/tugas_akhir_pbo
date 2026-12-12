from database.database import koneksi


class getIn:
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
