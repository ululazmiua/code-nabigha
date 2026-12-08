# class attribute berbeda dengan instance attribute
# class attribute adalah atribut yang dimiliki oleh class itu sendiri, artinya semua object dari class tersebut akan memiliki class attribute yang sama
# class attribute bisa diakses oleh semua object dari class tersebut
# instance attibute hanya dimiliki oleh object itu sendiri

class Mobil:
    # class attribute (bisa diakses oleh semua object)
    made_in = "Indonesia"

    def __init__(self, merk, tipe, warna):
        # instance attribute
        self.merk = merk
        self.tipe = tipe
        self.warna = warna


avanza = Mobil("toyota", "medium", "hitam")
pajero = Mobil("mitsubishi", "high", "hitam")

print(avanza.merk)
print(pajero.merk)

print(avanza.made_in)
Mobil.made_in = "Jepang"
print(pajero.made_in)
print(avanza.made_in)