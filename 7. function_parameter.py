# function dengan paramater disebut function yang menerima nilai
# parameternya diisi didalam ()
# parameter itu bagaikan variable yang menyimpan nilai
# parameter itu bisa dipake di dalam functionnya
# parameter juga bisa lebih dari satu, jika lebih dari satu dipisah dengan koma

def masak_mie(jenis_mie, rebus_atau_goreng, jumlah_bumbu):
    print("buka dulu panci")
    print("masukkan air")
    print(f"rebus atau goreng: {rebus_atau_goreng}")
    print("masukkan mie")
    print("masukkan bumbu dengan jumlah", jumlah_bumbu)
    print("tunggu sampai mie matang")
    print("tuangkan ke piring")
    print(f"mie {jenis_mie} sudah siap")


masak_mie("indomie", "rebus", 6)