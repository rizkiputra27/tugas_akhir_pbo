import sys
from PyQt5.QtWidgets import QApplication
from views.login_view import LoginView
from models.getuser import LoginModel
from controllers.loginController import LoginController


if __name__ == "__main__":
    print("1. Aplikasi dimulai")

    app = QApplication(sys.argv)

    view = LoginView()
    print("2. View dibuat")

    model = LoginModel()
    print("3. Model dibuat")

    controller = LoginController(view, model)
    print("4. Controller dibuat")

    view.show()
    print("5. View ditampilkan")

    sys.exit(app.exec_())
    