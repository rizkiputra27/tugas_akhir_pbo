from database.database import koneksi

class getGudang:
    def ambil_gudang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = "select * from gudang"
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil
        except Exception as e:
            print(e)
            return []
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def ambil_gudang_barang(self):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
                SELECT id_gd, nama
                FROM gudang
                WHERE status = 'aktif'
            """
            cursor.execute(query)

            hasil = cursor.fetchall()
            return hasil
        except Exception as e:
            print(e)
            return []
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()


    def tambahGudang(self, nama, alamat, status):
        db = koneksi()
        cursor = None

        try:
            cursor = db.cursor(dictionary=True)

            query = """
            INSERT INTO gudang (nama, alamat, status)
            VALUES (%s, %s, %s)
            """
            data = (nama, alamat, status)
            cursor.execute(query, data)
            db.commit()

            return cursor.rowcount > 0
        except Exception as e:
            print(e)
            return False
        finally:
            if cursor is not None:
                cursor.close()

            if db is not None and db.is_connected():
                db.close()

    def updateGudang(self,id_gd, nama, alamat, status):
            db = koneksi()
            cursor = None
    
            try:
                cursor = db.cursor()
    
                query = """
                    UPDATE gudang
                    SET nama = %s,
                        alamat = %s,
                        status = %s
                    WHERE id_gd = %s
                """
    
                data = (
                    nama,
                    alamat,
                    status,
                    id_gd
                )
    
                cursor.execute(query, data)
                db.commit()
    
                return cursor.rowcount > 0
    
            except Exception as e:
                if db is not None and db.is_connected():
                    db.rollback()
    
                print("Error update Gudang:", e)
                return False
    
            finally:
                if cursor is not None:
                    cursor.close()
    
                if db is not None and db.is_connected():
                    db.close()

    def hapusGudang(self, id_gd):
    
            db = koneksi()
            cursor = None
    
            try:
                cursor = db.cursor()
    
                query = """
                    DELETE FROM gudang
                    WHERE id_gd = %s
                """
    
                cursor.execute(query, (id_gd,))
                db.commit()
    
                return cursor.rowcount > 0
    
            except Exception as e:
                if db is not None and db.is_connected():
                    db.rollback()
    
                print("Error hapus Gudang:", e)
                return False
    
            finally:
                if cursor is not None:
                    cursor.close()
    
                if db is not None and db.is_connected():
                    db.close()
    