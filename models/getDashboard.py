from database.database import koneksi


class getDashboard:

    # Mengambil jumlah data untuk kartu dashboard
    def ambil_ringkasan(self):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    (SELECT COUNT(*)
                     FROM barang) AS total_barang,

                    (SELECT COALESCE(SUM(stok), 0)
                     FROM barang) AS total_stok,

                    (SELECT COUNT(*)
                     FROM barang
                     WHERE stok <= stok_minimum) AS stok_menipis,

                    (SELECT COUNT(*)
                     FROM gudang) AS total_gudang
            """

            cursor.execute(query)

            return cursor.fetchone()

        except Exception as e:
            print("Error mengambil ringkasan dashboard:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            if db:
                db.close()


    # Mengambil informasi stok barang
    def ambil_data_stok(self):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    nama_barang,
                    stok,
                    satuan,
                    stok_minimum,

                    CASE
                        WHEN stok <= stok_minimum
                        THEN 'Menipis'
                        ELSE 'Aman'
                    END AS status

                FROM barang
                WHERE stok < stok_minimum
                ORDER BY nama_barang ASC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            print("Error mengambil data stok:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            if db:
                db.close()

    
    # Mengambil data transaksi barang masuk dan keluar selama 7 hari
    def ambil_grafik_transaksi(self):

        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT
                    tanggal,
                    'Masuk' AS jenis,
                    SUM(jumlah) AS total
                FROM barang_masuk
                WHERE tanggal >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                  AND tanggal <= CURDATE()
                GROUP BY tanggal

                UNION ALL

                SELECT
                    tanggal,
                    'Keluar' AS jenis,
                    SUM(jumlah) AS total
                FROM barang_keluar
                WHERE tanggal >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                  AND tanggal <= CURDATE()
                GROUP BY tanggal

                ORDER BY tanggal ASC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            print("Error mengambil grafik transaksi:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            if db:
                db.close()
