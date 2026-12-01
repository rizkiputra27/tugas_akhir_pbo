from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PyQt5.QtGui import QFont



class LoginView(QWidget):
    def __init__(self):
        super().__init__()

        self.fontStyle_form_label = QFont("Inter",8)
        self.fontStyle_form_label.setBold(True)

        self.label_login = QLabel("Halaman Login Admin",self)
        self.label_login.move(100,10)
        self.fontStyle_utama = QFont("Arial",24)
        self.fontStyle_utama.setBold(True)
        self.label_login.setFont(self.fontStyle_utama)

        self.label_username = QLabel("Username", self)
        self.label_username.move(200, 90)
        self.label_username.setFont(self.fontStyle_form_label)

        self.input_user = QLineEdit(self)
        self.input_user.setPlaceholderText("Username")
        self.input_user.move(200, 110)

        self.label_password = QLabel("Password",self)
        self.label_password.move(200,140)
        self.setFont(self.fontStyle_form_label)

        self.input_password = QLineEdit(self)
        self.input_password.setPlaceholderText("Password")
        self.input_password.move(200,160)

        self.btn_login = QPushButton("Masuk", self)
        self.btn_login.move(250, 190)

        self.setWindowTitle("Halaman Login.")
        self.resize(600, 300)
