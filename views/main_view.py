from PyQt5.QtWidgets import QMainWindow, QStackedWidget
from views.login_view import LoginView
from views.dashboard import Inventaris


class main_window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplikasi Inventaris barang dan Gudang")
        self.resize(600,400)


        # Wadah stackedWidget
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        # Inisialisasi semua class view
        self.login_view = LoginView()
        self.dashboard = Inventaris()


        # Masukkan ke dalam stack(sesuai index)
        self.stack.addWidget(self.login_view)