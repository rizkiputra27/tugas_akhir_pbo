from PyQt5.QtWidgets import QMainWindow, QWidget, QStackedWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PyQt5.QtCore import QTimer
from datetime import datetime

# Import Halaman
from views.dashboard import DashboardView
from views.mater_barang import MasterBarang
from views.stok_in import StokIn
from views.stok_out import StokOut
from views.manajemen_stok import StokView
from views.manajemen_gud import ManajemenGudang
from views.manajemen_sup import ManajemenSup
from views.laporan import Laporan

# Import Model & Controller Supplier
from models.supplier import SupplierModel
from controllers.supplierController import SupplierController

# Import Model & Controller Stok
from models.stok import StokModel
from controllers.stokController import StokController


class MainViews(QMainWindow):
    def __init__(self, username, role):
        super().__init__()
        self.setWindowTitle("Aplikasi Inventaris barang dan Gudang")
        self.showMaximized()

        # ---------- Layout Utama ----------
        central = QWidget()
        self.setCentralWidget(central)

        layout_utama = QHBoxLayout(central)
        layout_utama.setContentsMargins(0, 0, 0, 0)
        layout_utama.setSpacing(0)

        # ----------- Sidebar----------
        sidebar = QFrame()
        sidebar.setFixedWidth(300)
        sidebar.setStyleSheet("""
            QFrame {
                background-color : #1F3F66;
            }
        """)

        layout_sidebar = QVBoxLayout(sidebar)
        layout_sidebar.setContentsMargins(15, 20, 15, 20)

        judul = QLabel("Stok Py")
        judul.setStyleSheet("""
            color : #FFD93A;
            font-size : 30px;
            font-weight : bold;
        """)

        # ----------Content Area
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("""
            QStackedWidget {
                background-color : #F4F6F9;
            }
        """)

        # --------- Tombol sidebar
        self.btn_dashboard = QPushButton("🛖 Dashbord") #1
        self.btn_masterBarang = QPushButton("🎁 Master Barang") #2
        self.btn_stokIn = QPushButton("➕ Stok In") #3
        self.btn_stokOut = QPushButton("➖ Stock Out") #4
        self.btn_manajemenStok = QPushButton(" Manajemen Stok") #5
        self.btn_manajemenSup = QPushButton("Manajemen Suplier") #6
        self.btn_manajemenGudang = QPushButton("🏪 Manajemen Gudang") #7
        self.btn_laporan = QPushButton("💬 Laporan") #8

        # Inisialisasi semua class view
        self.dashboard = DashboardView()
        self.master_barang = MasterBarang()
        self.stok_in = StokIn()
        self.stok_out = StokOut()
        self.manajemen_stok = StokView()
        self.manajemen_sup = ManajemenSup()
        self.manajemen_gud = ManajemenGudang()
        self.laporan = Laporan()

        # Hubungkan Model & Controller Supplier
        self.supplier_model = SupplierModel()
        self.supplier_controller = SupplierController(
            view=self.manajemen_sup,
            model=self.supplier_model
        )

        # Hubungkan Model & Controller Stok
        self.stok_model = StokModel()
        self.stok_controller = StokController(
            view=self.manajemen_stok,
            model=self.stok_model
        )

        # --------- Masukkan halaman ke stack
        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.master_barang)
        self.stack.addWidget(self.stok_in)
        self.stack.addWidget(self.stok_out)
        self.stack.addWidget(self.manajemen_stok)
        self.stack.addWidget(self.manajemen_sup)
        self.stack.addWidget(self.manajemen_gud)
        self.stack.addWidget(self.laporan)

        daftar_tombol = [
            self.btn_dashboard,
            self.btn_masterBarang,
            self.btn_stokIn,
            self.btn_stokOut,
            self.btn_manajemenStok,
            self.btn_manajemenSup,
            self.btn_manajemenGudang,
            self.btn_laporan
        ]

        layout_sidebar.addWidget(judul)
        layout_sidebar.addSpacing(40)

        for tombol in daftar_tombol:
            tombol.setCheckable(True)
            tombol.setAutoExclusive(True)
            tombol.setStyleSheet("""
                QPushButton {
                    color : white;
                    background-color : #1F3F66;
                    border : none;
                    padding : 12px;
                    text-align: left;
                    font-size: 14px;
                }

                QPushButton:hover {
                    background-color: #3F5A7C;
                    border-radius: 5px;
                }

                QPushButton:checked {
                    background-color: #3F5A7C;
                    border-radius: 5px;
                    font-weight: bold;
                }
            """)
            layout_sidebar.addWidget(tombol)

        self.btn_dashboard.setChecked(True)

        def buka_stok():
            self.stack.setCurrentWidget(self.manajemen_stok)
            self.stok_controller.muat_data_stok()

        def buka_supplier():
            self.stack.setCurrentWidget(self.manajemen_sup)
            self.supplier_controller.load_data()

        self.btn_dashboard.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.dashboard)
        )
        self.btn_masterBarang.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.master_barang)
        )
        self.btn_stokIn.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.stok_in)
        )
        self.btn_stokOut.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.stok_out)
        )
        self.btn_manajemenStok.clicked.connect(buka_stok)
        self.btn_manajemenSup.clicked.connect(buka_supplier)
        self.btn_manajemenGudang.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.manajemen_gud)
        )
        self.btn_laporan.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.laporan)
        )

        layout_sidebar.addStretch()

        jam = QLabel()
        jam.setStyleSheet("""
            font-size: 15px;
            color: #EDEDDE;
            font-weight: bold;
        """)
        layout_sidebar.addWidget(jam)

        def update_jam():
            waktu = datetime.now()
            jam.setText(waktu.strftime("%H:%M:%S\n%d-%m-%Y"))

        self.timer = QTimer(self)
        self.timer.timeout.connect(update_jam)
        self.timer.start(1000)
        update_jam()

        akun = QLabel(f"Selamat datang,{username}")
        akun.setStyleSheet("""
            QLabel {
                color: #EDEDDE;
                font-size:25px;
                font-weight: bold;
            }
        """)
        layout_sidebar.addWidget(akun)

        # Gabungkan halaman
        layout_utama.addWidget(sidebar)
        layout_utama.addWidget(self.stack)