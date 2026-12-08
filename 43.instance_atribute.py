# instance attribute adalah atribut yang dimiliki oleh setiap instance/object dari sebuah kelas.
# def __init__() => itu adalah construktor, yang dimana akan dijalankan otomatis ketika object dibuat dari class tersebut
# self => itu seperti penunjuk ke object itu sendiri
# self.nama => itu adalah instance attribute/object attribute

class Siswa:
    # constructor __init__() akan dijalankan otomatis ketika object dibuat
    def __init__(self, nama, kelas, gender, umur, jurusan):
        # attribute object/instance attribute
        self.nama = nama 
        self.kelas = kelas
        print(f"Object {self.nama} berhasil dibuat")


nabigh = Siswa("Nabigh", "XI RPL 1", "Laki-laki", 16, "Rekayasa Perangkat Lunak")

# mengakses attibute
print(nabigh.nama)
print(nabigh.kelas)
print(nabigh.gender)
print(nabigh.umur)
print(nabigh.jurusan)
# print(nabigh.tidak_ada) error karena tidak ada attribute dengan nama "tidak_ada" pada object nabigh

# mengubah attribute
nabigh.nama = "Nabigh Asyam"
print(nabigh.nama)

# menambah attribute
nabigh.hobi = ["main game", "nonton", "tidur"]

print(nabigh.hobi)


# tiap object memiliki instance attribute sendiri
nabigh = Siswa("Nabigh", "XI RPL 1", "Laki-laki", 16, "Rekayasa Perangkat Lunak")

asyam = Siswa("asyam", "X RPL 3", "laki-laki", 20, "Rekayasa Perangkat Lunak")

print(nabigh.umur)
print(asyam.umur)