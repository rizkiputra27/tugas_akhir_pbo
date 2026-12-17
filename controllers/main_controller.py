
import traceback

from views.main_view import MainViews

from models.supplier import SupplierModel
from controllers.supplierController import SupplierController

from models.stok import StokModel
from controllers.stokController import StokController

from models.getBarang import getBarang
from controllers.barangController import BarangController

from models.getGudang import getGudang
from controllers.gudangController import GudangController

from models.getStokIn import getIn
from controllers.stokInController import StokInController

from models.getStokout import getOut
from controllers.stokoutController import StokOutController

from models.getDashboard import getDashboard
from controllers.dashboardController import DashboardController


class MainController:

    def __init__(self, username, role, id_user):

        try:

            # Membuat View
            self.view = MainViews(username, role, id_user)

            # Controller Supplier
            self.supplier_controller = SupplierController(
                view=self.view.manajemen_sup,
                model=SupplierModel()
            )

            # Controller Stok
            self.stok_controller = StokController(
                view=self.view.manajemen_stok,
                model=StokModel()
            )

            # Controller Barang
            self.barang_controller = BarangController(
                view=self.view.master_barang,
                model=getBarang(),
                main_controller = self
            )

            # Controller Gudang
            # Controller Gudang
            self.gudang_controller = GudangController(
                view=self.view.manajemen_gud,
                model=getGudang(),
                main_controller=self,
                barang_controller=self.barang_controller
            )

            # Controller Dashboard
            self.model_dashboard = getDashboard()

            self.controller_dashboard = DashboardController(
                view=self.view.dashboard,
                model=self.model_dashboard
            )

            # Controller Stok In
            self.stokIn_controller = StokInController(
                view=self.view.stok_in,
                model=getIn(id_user),
                main_controller=self
            )

            # Controller Stok Out
            self.stokOut_controller = StokOutController(
                view=self.view.stok_out,
                model=getOut(id_user),
                main_controller=self
            )

            # Menghubungkan tombol navigasi
            self.hubungkan_tombol()

        except Exception:
            traceback.print_exc()

    # Menghubungkan tombol navigasi
    def hubungkan_tombol(self):

        self.view.btn_dashboard.clicked.connect(
            self.buka_dashboard
        )

        self.view.btn_masterBarang.clicked.connect(
            lambda: self.buka_halaman(self.view.master_barang)
        )

        self.view.btn_stokIn.clicked.connect(
            self.buka_stok_in
        )

        self.view.btn_stokOut.clicked.connect(
            self.buka_stok_out
        )

        self.view.btn_manajemenGudang.clicked.connect(
            self.buka_gudang
        )

        self.view.btn_manajemenStok.clicked.connect(
            self.buka_stok
        )

        self.view.btn_manajemenSup.clicked.connect(
            self.buka_supplier
        )

    # Membuka halaman
    def buka_halaman(self, halaman):

        # Jika meninggalkan halaman Stok In
        if self.view.stack.currentWidget() == self.view.stok_in:
            self.stokIn_controller.kosongkan_form()

        self.view.stack.setCurrentWidget(halaman)

    # Membuka dashboard
    def buka_dashboard(self):

        self.buka_halaman(self.view.dashboard)

        # Memuat ulang dashboard
        self.controller_dashboard.update_dashboard()

    # Membuka stok
    def buka_stok(self):

        self.buka_halaman(self.view.manajemen_stok)
        self.stok_controller.load_data()

    # Membuka supplier
    def buka_supplier(self):

        self.buka_halaman(self.view.manajemen_sup)
        self.supplier_controller.load_data()

    # Membuka stok masuk
    def buka_stok_in(self):

        self.buka_halaman(self.view.stok_in)
        self.stokIn_controller.muat_data_dropdown()

    # Membuka stok keluar
    def buka_stok_out(self):

        self.buka_halaman(self.view.stok_out)
        self.stokOut_controller.muat_data_dropdown()

    # Membuka barang
    def tambah_barang(self):

        self.buka_halaman(self.view.master_barang)
        self.barang_controller.tambahBarang()

    # Membuka gudang
    def buka_gudang(self):

        self.buka_halaman(self.view.manajemen_gud)
        self.gudang_controller.load_data()

    # Menampilkan aplikasi
    def tampilkan(self):

        self.view.show()
