from database.database import koneksi

class getDashboard:
    def ambil_barang_dashboard(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "select nama_barang,satuan,stok,stok_minimum from barang"
            cursor.execute(query)
            hasil = cursor.fetchall()

            return hasil
        except Exception as e:
            print('Error saat mengambil barang')
            return []
        finally:
            if cursor is not None:
                cursor.close()
            if db is not None and db.is_connected():
                db.close()
