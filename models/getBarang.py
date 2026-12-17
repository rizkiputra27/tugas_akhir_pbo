
from database.database import koneksi
import qrcode
from io import BytesIO


class getBarang:

    # Membuat gambar QR Code
    def buat_qrcode(self, kode_barang):

        qr = qrcode.make(kode_barang)

        buffer = BytesIO()
        qr.save(buffer, format="PNG")

        return buffer.getvalue()

    # Mengambil seluruh data barang
    def ambil_barang(self):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    b.id_barang,
                    b.kode_barang,
                    b.id_kategori,
                    b.nama_barang,
                    b.satuan,
                    b.stok,
                    b.stok_minimum,
                    b.qr_code,
                    g.nama AS gudang
                FROM barang b
                LEFT JOIN gudang g
                    ON b.gudang = g.id_gd
            """

            cursor.execute(query)
            hasil = cursor.fetchall()

            return hasil

        except Exception as e:
            print(f"Error mengambil barang: {e}")
            return []

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    # Menambahkan barang beserta QR Code
    def tambahBarang(
        self, kd_brg, kategori, nama,
        satuan, stok, stok_minimum, gudang
    ):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            # Membuat QR Code
            gambar_qr = self.buat_qrcode(kd_brg)

            query = """
                INSERT INTO barang
                (
                    kode_barang,
                    id_kategori,
                    nama_barang,
                    satuan,
                    stok,
                    stok_minimum,
                    gudang,
                    qr_code
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            data = (
                kd_brg,
                kategori,
                nama,
                satuan,
                stok,
                stok_minimum,
                gudang,
                gambar_qr
            )

            cursor.execute(query, data)
            db.commit()

            return cursor.rowcount > 0

        except Exception as e:

            if db is not None and db.is_connected():
                db.rollback()

            print(f"Error menambahkan barang: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    # Mengubah data barang
    def updateBarang(
        self, id_barang, kd_brg, nama,
        satuan, stok_minimum, gudang
    ):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor()

            # Membuat QR Code berdasarkan kode barang
            gambar_qr = self.buat_qrcode(kd_brg)

            query = """
                UPDATE barang
                SET kode_barang = %s,
                    nama_barang = %s,
                    satuan = %s,
                    stok_minimum = %s,
                    gudang = %s,
                    qr_code = %s
                WHERE id_barang = %s
            """

            data = (
                kd_brg,
                nama,
                satuan,
                stok_minimum,
                gudang,
                gambar_qr,
                id_barang
            )

            cursor.execute(query, data)
            db.commit()

            return True

        except Exception as e:

            if db is not None and db.is_connected():
                db.rollback()

            print("Error update barang:", e)
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()


    # Menghapus barang
    # def hapusBarang(self, id_barang):

    #     db = koneksi()
    #     cursor = None

    #     try:
    #         cursor = db.cursor()

    #         query = """
    #             DELETE FROM barang
    #             WHERE id_barang = %s
    #         """

    #         cursor.execute(query, (id_barang,))
    #         db.commit()

    #         return cursor.rowcount > 0

    #     except Exception as e:

    #         if db is not None and db.is_connected():
    #             db.rollback()

    #         print("Error hapus barang:", e)
    #         return False

    #     finally:
    #         if cursor is not None:
    #             cursor.close()

    #         if db is not None and db.is_connected():
    #             db.close()
