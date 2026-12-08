# instance attribute adalah atribut yang dimiliki oleh setiap instance/object dari sebuah kelas.
# def __init__() => itu adalah construktor khusus, yang dimana akan dijalankan otomatis ketika object dibuat dari class tersebut
# self => itu seperti penunjuk ke object itu sendiri
# self.nama => itu adalah instance attribute/object attribute(atturibute yand imiliki oleh object tersebut)

class Mobil:
    def __init__(self, merk, tahun, warna):
        self.merk = merk
        self.tahun = tahun
        self.warna = warna

pajero = Mobil("mistubishi", 2025, "hitam")
print(type(pajero))
print(pajero.merk)
print(pajero.tahun)
print(pajero.warna)

avanza = Mobil("toyota", 2018, "putih")
print(type(avanza))
print(avanza.merk)
print(avanza.tahun)
print(avanza.warna)