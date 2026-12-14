from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QCheckBox,
    QPushButton, QLabel
)
from PyQt5.QtGui import QFont, QIcon, QPixmap, QPainter, QColor
from PyQt5.QtCore import Qt, QRect


# ---------------------------------------------------------
# Pengaturan logo
# ---------------------------------------------------------
TINGGI_LOGO = 250          # perbesar/perkecil sesuai selera (80-100 disarankan)
PANGKAS_LOGO = True       # True = buang margin transparan di sekeliling PNG


def pangkas_transparan(pixmap):
    """Memotong area transparan di sekeliling gambar agar logo tidak tampak kecil."""
    img = pixmap.toImage()
    if not img.hasAlphaChannel():
        return pixmap

    w, h = img.width(), img.height()
    kiri, atas, kanan, bawah = w, h, -1, -1

    for y in range(h):
        for x in range(w):
            if (img.pixel(x, y) >> 24) & 0xFF > 0:
                if x < kiri:
                    kiri = x
                if x > kanan:
                    kanan = x
                if y < atas:
                    atas = y
                if y > bawah:
                    bawah = y

    if kanan < 0:  # gambar sepenuhnya transparan
        return pixmap
    return pixmap.copy(QRect(kiri, atas, kanan - kiri + 1, bawah - atas + 1))


class PanelKiri(QWidget):
    """Panel ungu dengan bentuk dekoratif (digambar manual)."""

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()

        # Latar
        p.fillRect(self.rect(), QColor("#4F46E5"))

        p.setPen(Qt.NoPen)

        # Kotak kanan atas
        p.setBrush(QColor("#6366F1"))
        p.drawRect(w - 150, 0, 150, 150)

        # Kotak kiri bawah
        p.setBrush(QColor("#4338CA"))
        p.drawRect(0, h - 125, 125, 125)

        # Lingkaran kanan bawah
        p.setBrush(QColor("#818CF8"))
        p.drawEllipse(w - 112, h - 200, 112, 112)

        p.end()


class LoginView(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowIcon(QIcon("assets/logo window.png"))

        self.fontStyle_form_label = QFont("Inter", 8)
        self.fontStyle_form_label.setBold(True)

        # =====================================================
        # PANEL KIRI (branding)
        # =====================================================
        self.panel_kiri = PanelKiri(self)

        # Logo (dibungkus chip putih agar tetap terlihat di latar ungu)
        self.logo = QLabel(self.panel_kiri)
        self.logo.setObjectName("logo")
        gambar = QPixmap("assets/Logo StokPy@2x.png")
        if not gambar.isNull():
            if PANGKAS_LOGO:
                gambar = pangkas_transparan(gambar)
            gambar = gambar.scaledToHeight(TINGGI_LOGO, Qt.SmoothTransformation)
            self.logo.setPixmap(gambar)
        self.logo.setAlignment(Qt.AlignCenter)

        lbl_headline1 = QLabel("Kelola, pantau, dan", self.panel_kiri)
        lbl_headline1.setObjectName("headline1")
        lbl_headline2 = QLabel("kembangkan stok.", self.panel_kiri)
        lbl_headline2.setObjectName("headline2")

        lbl_tagline = QLabel("Aplikasi stok barang yang memudahkan tim Anda.", self.panel_kiri)
        lbl_tagline.setObjectName("tagline")
        lbl_tagline.setWordWrap(True)

        lbl_quote = QLabel("\"Pencatatan stok jadi dua kali lebih cepat.\"", self.panel_kiri)
        lbl_quote.setObjectName("quote")
        lbl_quote.setWordWrap(True)
        lbl_author = QLabel("Pengguna StokPy", self.panel_kiri)
        lbl_author.setObjectName("quoteAuthor")

        kiri = QVBoxLayout(self.panel_kiri)
        kiri.setContentsMargins(58, 50, 40, 50)
        kiri.setSpacing(0)
        kiri.addWidget(self.logo, alignment=Qt.AlignLeft)
        kiri.addStretch(2)
        kiri.addWidget(lbl_headline1)
        kiri.addWidget(lbl_headline2)
        kiri.addSpacing(18)
        kiri.addWidget(lbl_tagline)
        kiri.addStretch(3)
        kiri.addWidget(lbl_quote)
        kiri.addSpacing(4)
        kiri.addWidget(lbl_author)

        # =====================================================
        # PANEL KANAN (form)
        # =====================================================
        self.panel_kanan = QWidget(self)
        self.panel_kanan.setObjectName("panelKanan")

        lbl_judul = QLabel("Selamat datang", self.panel_kanan)
        lbl_judul.setObjectName("judul")
        lbl_sub = QLabel("Masuk untuk melanjutkan ke StokPy.", self.panel_kanan)
        lbl_sub.setObjectName("subjudul")

        self.label_username = QLabel("Username", self.panel_kanan)
        self.label_username.setFont(self.fontStyle_form_label)

        self.input_user = QLineEdit(self.panel_kanan)
        self.input_user.setPlaceholderText("Username")
        self.input_user.setFixedHeight(52)

        self.label_password = QLabel("Password", self.panel_kanan)
        self.label_password.setFont(self.fontStyle_form_label)

        self.input_password = QLineEdit(self.panel_kanan)
        self.input_password.setPlaceholderText("Password")
        self.input_password.setEchoMode(QLineEdit.Password)
        self.input_password.setFixedHeight(52)

        self.check_password = QCheckBox("Tampilkan Password", self.panel_kanan)
        self.check_password.setCursor(Qt.PointingHandCursor)
        self.check_password.stateChanged.connect(self.tampilkan_pass)

        self.btn_login = QPushButton("Masuk", self.panel_kanan)
        self.btn_login.setObjectName("btnLogin")   # supaya QMessageBox tidak ikut ter-style
        self.btn_login.setFixedHeight(56)
        self.btn_login.setCursor(Qt.PointingHandCursor)
        self.btn_login.setDefault(True)

        # Enter pada input = klik tombol masuk
        self.input_user.returnPressed.connect(self.btn_login.click)
        self.input_password.returnPressed.connect(self.btn_login.click)

        # Wadah form (lebar maksimum supaya tetap rapi di jendela lebar)
        form = QWidget(self.panel_kanan)
        form.setMaximumWidth(450)
        form.setObjectName("form")

        fl = QVBoxLayout(form)
        fl.setContentsMargins(0, 0, 0, 0)
        fl.setSpacing(0)
        fl.addWidget(lbl_judul)
        fl.addSpacing(2)
        fl.addWidget(lbl_sub)
        fl.addSpacing(26)
        fl.addWidget(self.label_username)
        fl.addSpacing(8)
        fl.addWidget(self.input_user)
        fl.addSpacing(18)
        fl.addWidget(self.label_password)
        fl.addSpacing(8)
        fl.addWidget(self.input_password)
        fl.addSpacing(16)
        fl.addWidget(self.check_password)
        fl.addSpacing(20)
        fl.addWidget(self.btn_login)

        kanan = QVBoxLayout(self.panel_kanan)
        kanan.setContentsMargins(56, 0, 56, 0)
        kanan.addStretch()
        kanan.addWidget(form, alignment=Qt.AlignHCenter)
        kanan.addStretch()

        # =====================================================
        # LAYOUT UTAMA (50 : 50)
        # =====================================================
        utama = QHBoxLayout(self)
        utama.setContentsMargins(0, 0, 0, 0)
        utama.setSpacing(0)
        utama.addWidget(self.panel_kiri, 1)
        utama.addWidget(self.panel_kanan, 1)
        self.setStyleSheet(self.stylesheet())
        self.setWindowTitle("Halaman Login")
        self.setMinimumSize(900, 600)

        # Tampilkan form login dalam keadaan maksimal
        self.showMaximized()

    def stylesheet(self):
        return """
        /* ---------- Panel kiri ---------- */
        #logo {
            background-color: #FFFFFF;
            border-radius: 12px;
            padding: 10px 16px;
        }
        #headline1 {
            color: #FFFFFF;
            font-size: 28pt;
            font-weight: bold;
            background: transparent;
        }
        #headline2 {
            color: #C7D2FE;
            font-size: 28pt;
            font-weight: bold;
            background: transparent;
        }
        #tagline {
            color: #EEF2FF;
            font-size: 11pt;
            background: transparent;
        }
        #quote {
            color: #FFFFFF;
            font-size: 10pt;
            background: transparent;
        }
        #quoteAuthor {
            color: #C7D2FE;
            font-size: 9pt;
            background: transparent;
        }

        /* ---------- Panel kanan ---------- */
        #panelKanan {
            background-color: #FFFFFF;
        }
        #form {
            background: transparent;
        }
        #judul {
            color: #0F172A;
            font-size: 26pt;
            font-weight: bold;
            background: transparent;
        }
        #subjudul {
            color: #6B7280;
            font-size: 10pt;
            background: transparent;
        }
        #panelKanan QLabel {
            color: #111827;
            background: transparent;
        }

        QLineEdit {
            background-color: #F9FAFB;
            border: 1px solid #E5E7EB;
            border-radius: 12px;
            padding: 0 16px;
            font-size: 10.5pt;
            color: #111827;
            selection-background-color: #4F46E5;
        }
        QLineEdit:hover {
            border: 1px solid #C7D2FE;
        }
        QLineEdit:focus {
            background-color: #FFFFFF;
            border: 1px solid #4F46E5;
        }

        QCheckBox {
            color: #374151;
            font-size: 9.5pt;
            spacing: 10px;
            background: transparent;
        }
        QCheckBox::indicator {
            width: 18px;
            height: 18px;
            border-radius: 5px;
            border: 1.5px solid #D1D5DB;
            background: #FFFFFF;
        }
        QCheckBox::indicator:hover {
            border: 1.5px solid #4F46E5;
        }
        QCheckBox::indicator:checked {
            background: #4F46E5;
            border: 1.5px solid #4F46E5;
        }

        /* ---------- Tombol Masuk (hanya btn_login) ---------- */
        #btnLogin {
            background-color: #4F46E5;
            color: #FFFFFF;
            border: none;
            border-radius: 14px;
            font-size: 11pt;
            font-weight: bold;
        }
        #btnLogin:hover {
            background-color: #4338CA;
        }
        #btnLogin:pressed {
            background-color: #3730A3;
        }

        /* ---------- QMessageBox (serasi dengan tema) ----------
           Hapus blok ini kalau ingin tampilan bawaan sistem. */
        QMessageBox QPushButton {
            background-color: #4F46E5;
            color: #FFFFFF;
            border: none;
            border-radius: 8px;
            padding: 8px 24px;
            min-width: 70px;
            font-weight: bold;
        }
        QMessageBox QPushButton:hover {
            background-color: #4338CA;
        }
        """

    def tampilkan_pass(self, state):
        if state:
            self.input_password.setEchoMode(QLineEdit.Normal)
        else:
            self.input_password.setEchoMode(QLineEdit.Password)