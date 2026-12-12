from PyQt5.QtWidgets import QMessageBox
from controllers.main_controller import MainController

class LoginController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        self.controller = None

        self.view.btn_login.clicked.connect(self.proses_login)

    def proses_login(self):
        username = self.view.input_user.text().strip()
        password = self.view.input_password.text()

        if not username or not password:
            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Username dan password harus diisi!"
            )
            return

        try:
            users = self.model.cek_login()

            for user in users:
                if user["username"] == username:

                    if user["password"] == password:
                        QMessageBox.information(
                            self.view,
                            "Informasi",
                            "Login berhasil!"
                        )

                        self.controller = MainController(
                            username=user['username'],
                            role = user['role'],
                            id_user = user['id_user']
                        )
                        self.controller.tampilkan()
                        self.view.close()
                        return

                    QMessageBox.warning(
                        self.view,
                        "Peringatan",
                        "Password salah!"
                    )
                    return

            QMessageBox.warning(
                self.view,
                "Peringatan",
                "Username tidak ditemukan!"
            )

        except Exception as e:
            QMessageBox.critical(
                self.view,
                "Kesalahan",
                str(e)
            )