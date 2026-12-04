from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QCheckBox,QPushButton, QLabel
from PyQt5.QtGui import QFont,QIcon,QPixmap



class LoginView(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowIcon(QIcon("assets/logo window.png"))

        self.fontStyle_form_label = QFont("Inter",8)
        self.fontStyle_form_label.setBold(True)

        self.logo = QLabel(self)

        gambar = QPixmap("assets/Logo StokPy@2x.png")
        gambar = gambar.scaled(800,600)

        self.logo.setPixmap(gambar)

        self.logo.move(200,-30)

        self.logo.resize(400,350)

        self.label_username = QLabel("Username", self)
        self.label_username.move(300, 230)
        self.label_username.setFont(self.fontStyle_form_label)

        self.input_user = QLineEdit(self)
        self.input_user.setPlaceholderText("Username")
        self.input_user.setFixedWidth(200)
        self.input_user.move(300, 250)

        self.label_password = QLabel("Password",self)
        self.label_password.move(300,280)
        self.label_password.setFont(self.fontStyle_form_label)

        self.input_password = QLineEdit(self)
        self.input_password.setPlaceholderText("Password")
        self.input_password.setEchoMode(QLineEdit.Password)
        self.input_password.setFixedWidth(200)
        self.input_password.move(300,300)

        self.check_password = QCheckBox("Tampilkan Password",self)
        self.check_password.stateChanged.connect(self.tampilkan_pass)

        self.check_password.move(520,300)

        self.btn_login = QPushButton("Masuk", self)
        self.btn_login.move(360, 340)

        self.setWindowTitle("Halaman Login.")
        self.resize(800, 500)

    def tampilkan_pass(self,state):
        if state:
            self.input_password.setEchoMode(QLineEdit.Normal)
        else:
            self.input_password.setEchoMode(QLineEdit.Password)
