# method
# method adalah function yang dibuat didalam class
# semua function yang ada di dalam class disebut method
# parameter self => itu seperti penunjuk ke object itu sendiri, artinya bisa mengakses semua attribute yang melekat dengan self/object itu sendiri


class Sekolah():
    def __init__(self, nama, alamat, jumlah_siswa):
        self.nama = nama
        self.alamat = alamat
        self.jumlah_siswa = jumlah_siswa

    def ucapan_selamat_datang(self, mau_ke_siapa):
        print(f"selamat datang {mau_ke_siapa} di sekolah  {self.nama}, dengan jumlah siswa: {self.jumlah_siswa} orang")


smk1 = Sekolah("SMK Negeri 1", "Jl. Raya No. 1", 1000)
smk1.ucapan_selamat_datang("nabigh")