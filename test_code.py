from models.getuser import LoginModel

print("1. Membuat Model", flush=True)

model = LoginModel()

print("2. Memanggil cek_login()", flush=True)

try:
    hasil = model.cek_login()

    print("3. Model berhasil", flush=True)
    print("Data user:", hasil, flush=True)

except Exception as e:
    print("ERROR:", repr(e), flush=True)