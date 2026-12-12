from database.database import koneksi

class LoginModel:
    def cek_login(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "SELECT id_user,username, password, role FROM users"
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()