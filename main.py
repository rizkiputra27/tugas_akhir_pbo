import sys
from PyQt5.QtWidgets import QApplication
from views.login_view import LoginView
from models.getuser import LoginModel
from controllers.loginController import LoginController
import traceback


if __name__ == "__main__":
    try:
        app = QApplication(sys.argv)

        view = LoginView()

        model = LoginModel()

        controller = LoginController(view, model)

        view.show()

        sys.exit(app.exec_())

    except Exception:
        traceback.print_exc()