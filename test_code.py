import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QFrame, QLabel, QPushButton,
QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt
class JendelaUtama(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sidebar Navigasi")
        self.resize(820, 520)
        # ---------- SIDEBAR ----------
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(220)
        self.sidebar.setStyleSheet("background-color: #1E293B;")
        layout_sidebar = QVBoxLayout()
        layout_sidebar.setContentsMargins(12, 20, 12, 20)
        layout_sidebar.setSpacing(8)
        judul = QLabel("INVENTARIS")
        judul.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        layout_sidebar.addWidget(judul)
        layout_sidebar.addSpacing(16)
        gaya_tombol = """
        QPushButton {
        color: #CBD5E1;
        background-color: transparent;
        border: none;
        text-align: left;
        padding: 10px 14px;
        font-size: 14px;
        }
        QPushButton:hover { background-color: #334155; color: white; }
        """
        for nama in ["Dashboard", "Data Barang", "Data Kategori",
                    "Data Gudang", "Data Rak", "Laporan"]:
            tombol = QPushButton(nama)
            tombol.setStyleSheet(gaya_tombol)
            layout_sidebar.addWidget(tombol)
        layout_sidebar.addStretch() # dorong tombol berikutnya ke bawah
        tombol_pengaturan = QPushButton("Pengaturan")
        tombol_pengaturan.setStyleSheet(gaya_tombol)
        layout_sidebar.addWidget(tombol_pengaturan)
        self.sidebar.setLayout(layout_sidebar)
        # ---------- AREA KONTEN ----------
        self.konten = QLabel("Area Konten")
        self.konten.setAlignment(Qt.AlignCenter)
        self.konten.setStyleSheet("background-color: #F1F5F9; font-size: 20px;")
        # ---------- SUSUN BERDAMPINGAN ----------
        layout_utama = QHBoxLayout()
        layout_utama.setContentsMargins(0, 0, 0, 0)
        layout_utama.setSpacing(0)
        layout_utama.addWidget(self.sidebar)
        layout_utama.addWidget(self.konten)
        self.setLayout(layout_utama)
if __name__ == "__main__":
 app = QApplication(sys.argv)
 jendela = JendelaUtama()
 jendela.show()
 sys.exit(app.exec_())