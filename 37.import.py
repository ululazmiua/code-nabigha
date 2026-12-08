import math
# memanggil module math untuk menggunakan fungsi matematika
# http://docs.python.org/3.15/library/math.html#math.ceil
from alat2 import selamat_pagi, selamat_sore, selamat_malam
# dari file alat2.py ambil fungsi selamat_pagi

# konsep modular
# code reuse => menggunakan kembali code yang sudah dibuat (tulis sekali pakai berkali-kali)
# organisasi code => memisahkan code menjadi beberapa file agar lebih mudah dibaca dan dikelola
# colaboration => memudahkan beberapa orang untuk mengerjakan project yang sama
# maintenance => memudahkan untuk memperbaiki bug atau menambahkan fitur baru
# readability => memudahkan orang lain untuk membaca code kita

print(math.sqrt(16)) # akar 
print(math.pow(2, 3)) # pangkat
print(math.ceil(3.1)) # membulatkan ke atas
print(math.floor(3.9)) # membulatkan ke bawah
print(math.pi)
print(selamat_pagi("Budi"))
print(selamat_sore("Budi"))
print(selamat_malam("Budi"))