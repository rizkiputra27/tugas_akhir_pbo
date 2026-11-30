import mysql.connector

def koneksi():
    try:
        db = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "",
            database = "inventaris_barang"
        )
        return db
    except Exception as e:
        return