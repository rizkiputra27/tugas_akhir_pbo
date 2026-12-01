from database.database import koneksi

class LoginModel:

    def cek_login(self, username, password):

        db = koneksi()
        cursor = db.cursor(dictionary=True)

        query = """
            SELECT id_user, username, password, role
            FROM users
        """

        cursor.execute(query)

        user = cursor.fetchone()

        cursor.close()
        db.close()
        print (user)

        return user
a = LoginModel()
a.cek_login()
