from datetime import *
# library datetime digunakan untuk fungsionalitas yang berhubungan dengan tanggal dan waktu


# d = datetime(2026, 12, 1, 12) # membuat objek datetime dengan tanggal 1 Desember 2026 pukul 09:00:00
# print(d) # menampilkan objek datetime
# print(d.year) # menampilkan tahun dari objek datetime
# print(d.month) # menampilkan bulan dari objek datetime
# print(d.day) # menampilkan hari dari objek datetime
# print(d.hour) # menampilkan jam dari objek datetime
# print(d.minute) # menampilkan menit dari objek datetime
# print(d.second) # menampilkan detik dari objek datetime
# print(d.microsecond) # menampilkan mikrodetik dari objek datetime






# waktu_sekarang = datetime.now() # mendapatkan waktu saat ini
# print(waktu_sekarang) # menampilkan waktu saat ini


d = datetime(2026, 12, 1, 9, 0, 0) # membuat objek datetime dengan tanggal 1 Desember 2026 pukul 09:00:00
print(d)
print(d.strftime("%d--%m %Y %H:%M:%S %A %B")) # menampilkan objek datetime dalam format string





# menambah waktu
print((d + timedelta(days=3))) # menambahkan 1 hari ke objek datetime
print((d + timedelta(days=3)).day) # menambahkan 1 hari ke objek datetime