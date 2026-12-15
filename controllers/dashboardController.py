from PyQt5.QtWidgets import QMessageBox
import traceback


class dashboardController:
    def __init__(self,view,model):
        self.view = view
        self.model = model

        self.load_data()

    def load_data(self):
        try:
            data = self.model.ambil_barang_dashboard()
            total_data = len(data)
            print(total_data)

            if isinstance(data, str):
                raise Exception(data)

            self.view.kartu_barang(total_data)
        except Exception as e:
            traceback.print_exc() 