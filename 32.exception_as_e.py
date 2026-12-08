# cara menangani error dengan menggunakan try-except
# ini lebih bagus dibandingkan if-else
# try:
#     angka = int(input("masukkan angka: "))
#     print(10/angka)
# except ZeroDivisionError:
#     print("tidak boleh 0")


# # except untuk error tertentu
# try:
#     angka = int(input("masukkan angka: "))
#     print(10/angka)
# except ValueError: # error karena bukan angka tapi huruf
#     print("tolong masukkan angka")
# except ZeroDivisionError:
#     print("tidak boleh 0")
# except: # akan menangkap error selain yang disebutkan
#     print("sistem gagal")


# membaca pesan eror as e
# try:
#     angka = int(input("masukkan angka: "))
#     print(10/angka)
# except Exception as e:
#     print(f"pesan error:\n {e}")


# finaly dan else
# else akan dijalankan jika blok try berjalan secara mulus
# finaly akan dijalankan jika error maupun tidak, diakhir
try:
    angka = int(input("masukkan angka: "))
except Exception as e:
    print(f"pesan error:\n {e}")
else:
    print(10/angka)
finally:
    print("program selesai")


while True:
    try:
        inputan = int(input("masukkan password: "))
        if inputan in [111, 431, 123]:
            print("berhasil login")
            break
        else:
            print("password salah")
    except ValueError:
        print("password adalah angka")