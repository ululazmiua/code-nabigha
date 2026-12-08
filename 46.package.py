# kalau kita mau ambil function dari sebuah package
# pertama tambahkan file __init__.py di folder tersebut
# terus dipemanggilannya itu kita buat from namafolder import namafile
from organization import alat, hitung

alat.gergaji()

print(hitung.tambah(1, 2))



# kalau seandainya file __initnya itu diisi, maka untuk pemanggilannya bisa langsung sebutin functionya

# cara pertama => kurang bagus
# from organization2 import *

# gergaji()
# tambah(100, 2000)

# cara kedua => lebih bagus
import organization2

organization2.gergaji()
organization2.tambah(2, 4)

# tes.gergaji() # jika ada modul yang punya nama function yang sama, maka tidak bentrok