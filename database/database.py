# import mysql.connector
# import dialite


# def koneksi():
#     db = mysql.connector.connect(
#         host = "127.0.0.1",
#         user = "root",
#         password = "",
#         database = "inventaris_barang",
#         connection_timeout = 5
#     )
#     return db

import mysql.connector

def koneksi():
    print("DB 1: Memulai koneksi", flush=True)

    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="",
        database="inventaris_barang",
        port=3306,
        connection_timeout=5,
        use_pure=True
    )

    print("DB 2: Koneksi berhasil", flush=True)

    return db