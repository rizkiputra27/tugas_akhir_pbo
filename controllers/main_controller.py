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
            print("Stok In:", type(self.view.stok_in))
            print("Supplier:", type(self.view.manajemen_sup))
            print("Gudang:", type(self.view.manajemen_gud))
            print("Stack:", type(self.view.stack))

            # Membuat Controller Supplier
            self.supplier_controller = SupplierController(
                view=self.view.manajemen_sup,
                model=SupplierModel()
            )

            # Membuat Controller Stok
            self.stok_controller = StokController(
                view=self.view.manajemen_stok,
                model=StokModel()
            )

            # Membuat controller barang
            self.barang_controller = BarangController(
                view = self.view.master_barang,
                model = getBarang()
            )
            #Membuat controller gudang
            self.gudang_controller = GudangController(
                view = self.view.manajemen_gud,
                model = getGudang()
            )

            self.stokIn_controller = StokInController(
                view = self.view.stok_in,
                model = getIn(id_user)
            )

            self.stokOut_controller = StokOutController(
                view = self.view.stok_out,
                model = getOut(id_user)
            )

            self.model_dashboard = getDashboard()
            self.controller_dashboard = DashboardController(
            self.view.dashboard,
            self.model_dashboard
)
            # Menghubungkan tombol navigasi
            self.hubungkan_tombol()
        except Exception:
            traceback.print_exc()       

    def hubungkan_tombol(self):

        self.view.btn_dashboard.clicked.connect(
            lambda: self.buka_halaman(self.view.dashboard)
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
    def buka_halaman(self, halaman):
        # Jika meninggalkan halaman Stok In
        if self.view.stack.currentWidget() == self.view.stok_in:
            self.stokIn_controller.kosongkan_form()

        self.view.stack.setCurrentWidget(halaman)

    def buka_stok(self):
        self.buka_halaman(self.view.manajemen_stok)
        self.stok_controller.load_data()

    def buka_supplier(self):
        self.buka_halaman(self.view.manajemen_sup)
        self.supplier_controller.load_data()

    def buka_stok_in(self):
        self.buka_halaman(self.view.stok_in)
        # Perbarui dropdown
        self.stokIn_controller.muat_data_dropdown()

    def buka_stok_out(self):
        self.buka_halaman(self.view.stok_out)
        # Perbarui dropdown
        self.stokOut_controller.muat_data_dropdown()

    def tambah_barang(self):
        self.buka_halaman(self.view.master_barang)
        self.barang_controller.tambahBarang()

    def buka_gudang(self):
        self.buka_halaman(self.view.manajemen_gud)
        self.gudang_controller.load_data()

    def tampilkan(self):
        self.view.show()