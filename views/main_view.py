from PyQt5.QtWidgets import QMainWindow, QWidget, QStackedWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PyQt5.QtCore import QTimer, Qt
from datetime import datetime
import traceback

# Import Halaman
from views.dashboard import DashboardView
from views.mater_barang import MasterBarang
from views.stok_in import StokIn
from views.stok_out import StokOut
from views.manajemen_stok import StokView
from views.manajemen_gud import ManajemenGudang
from views.manajemen_sup import ManajemenSup


# Warna tema (sama dengan halaman login)
WARNA_UTAMA = "#1F3F66"
WARNA_UTAMA_GELAP = "#0A0448"
WARNA_AKSEN = "#C7D2FE"
WARNA_LATAR = "#F8FAFC"


class MainViews(QMainWindow):
    def __init__(self, username, role, id_user):
        try:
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
            sidebar.setObjectName("sidebar")
            sidebar.setFixedWidth(280)
            sidebar.setStyleSheet(f"""
                #sidebar {{
                    background-color : {WARNA_UTAMA};
                }}
                #sidebar QLabel {{
                    background: transparent;
                }}
            """)

            layout_sidebar = QVBoxLayout(sidebar)
            layout_sidebar.setContentsMargins(18, 28, 18, 24)
            layout_sidebar.setSpacing(4)

            judul = QLabel("Stok Py")
            judul.setStyleSheet(f"""
                color : #FFFFFF;
                font-size : 28px;
                font-weight : bold;
                padding-left: 8px;
            """)

            # Garis pemisah di bawah judul
            garis = QFrame()
            garis.setFixedHeight(1)
            garis.setStyleSheet("background-color: rgba(255, 255, 255, 0.22);")

            # ----------Content Area
            self.stack = QStackedWidget()
            self.stack.setStyleSheet(f"""
                QStackedWidget {{
                    background-color : {WARNA_LATAR};
                }}
            """)

            # --------- Tombol sidebar
            self.btn_dashboard = QPushButton("🛖 Dashbord") #1
            self.btn_masterBarang = QPushButton("🎁 Master Barang") #2
            self.btn_stokIn = QPushButton("➕ Stok In") #3
            self.btn_stokOut = QPushButton("➖ Stock Out") #4
            self.btn_manajemenStok = QPushButton("📦 Manajemen Stok") #5
            self.btn_manajemenSup = QPushButton("🚚 Manajemen Suplier") #6
            self.btn_manajemenGudang = QPushButton("🏪 Manajemen Gudang") #7

            # Inisialisasi semua class view
            self.dashboard = DashboardView()
            self.master_barang = MasterBarang()
            self.stok_in = StokIn()
            self.stok_out = StokOut()
            self.manajemen_stok = StokView()
            self.manajemen_sup = ManajemenSup()
            self.manajemen_gud = ManajemenGudang()


            # --------- Masukkan halaman ke stack
            self.stack.addWidget(self.dashboard)
            self.stack.addWidget(self.master_barang)
            self.stack.addWidget(self.stok_in)
            self.stack.addWidget(self.stok_out)
            self.stack.addWidget(self.manajemen_stok)
            self.stack.addWidget(self.manajemen_sup)
            self.stack.addWidget(self.manajemen_gud)

            daftar_tombol = [
                self.btn_dashboard,
                self.btn_masterBarang,
                self.btn_stokIn,
                self.btn_stokOut,
                self.btn_manajemenStok,
                self.btn_manajemenSup,
                self.btn_manajemenGudang
            ]

            layout_sidebar.addWidget(judul)
            layout_sidebar.addSpacing(14)
            layout_sidebar.addWidget(garis)
            layout_sidebar.addSpacing(22)

            for tombol in daftar_tombol:
                tombol.setCheckable(True)
                tombol.setAutoExclusive(True)
                tombol.setCursor(Qt.PointingHandCursor)
                tombol.setMinimumHeight(46)
                tombol.setStyleSheet(f"""
                    QPushButton {{
                        color : #EEF2FF;
                        background-color : transparent;
                        border : none;
                        border-radius: 12px;
                        padding : 0 16px;
                        text-align: left;
                        font-size: 14px;
                    }}

                    QPushButton:hover {{
                        background-color: rgba(255, 255, 255, 0.14);
                    }}

                    QPushButton:checked {{
                        background-color: #FFFFFF;
                        color: {WARNA_UTAMA};
                        font-weight: bold;
                    }}
                """)
                layout_sidebar.addWidget(tombol)

            self.btn_dashboard.setChecked(True)

            layout_sidebar.addStretch()

            # Kartu info bawah (jam + akun)
            kartu = QFrame()
            kartu.setObjectName("kartuInfo")
            kartu.setStyleSheet(f"""
                #kartuInfo {{
                    background-color: {WARNA_UTAMA_GELAP};
                    border-radius: 14px;
                }}
            """)
            layout_kartu = QVBoxLayout(kartu)
            layout_kartu.setContentsMargins(16, 14, 16, 14)
            layout_kartu.setSpacing(10)

            jam = QLabel()
            jam.setStyleSheet(f"""
                font-size: 15px;
                color: {WARNA_AKSEN};
                font-weight: bold;
                background: transparent;
            """)
            layout_kartu.addWidget(jam)

            def update_jam():
                waktu = datetime.now()
                jam.setText(waktu.strftime("%H:%M:%S\n%d-%m-%Y"))

            self.timer = QTimer(self)
            self.timer.timeout.connect(update_jam)
            self.timer.start(1000)
            update_jam()

            akun = QLabel(f"Selamat datang,\n{username}")
            akun.setWordWrap(True)
            akun.setStyleSheet("""
                QLabel {
                    color: #FFFFFF;
                    font-size: 15px;
                    font-weight: bold;
                    background: transparent;
                }
            """)
            layout_kartu.addWidget(akun)

            layout_sidebar.addWidget(kartu)

            # Gabungkan halaman
            layout_utama.addWidget(sidebar)
            layout_utama.addWidget(self.stack)
        except Exception:
            traceback.print_exc()
