from database.database import koneksi

class SupplierModel:
    def get_all(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT id_supplier, nama_supplier FROM supplier"
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def get_by_id(self, id_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT id_supplier, nama_supplier FROM supplier WHERE id_supplier = %s"
            cursor.execute(query, (id_supplier,))

            hasil = cursor.fetchone()
            return hasil

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def tambah_supplier(self, nama_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "INSERT INTO supplier (nama_supplier) VALUES (%s)"
            cursor.execute(query, (nama_supplier,))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def edit_supplier(self, id_supplier, nama_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "UPDATE supplier SET nama_supplier = %s WHERE id_supplier = %s"
            cursor.execute(query, (nama_supplier, id_supplier))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def hapus_supplier(self, id_supplier):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            query = "DELETE FROM supplier WHERE id_supplier = %s"
            cursor.execute(query, (id_supplier,))
            db.commit()

            return cursor.rowcount > 0

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()