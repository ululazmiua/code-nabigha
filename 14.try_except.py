# try-except => digunakan untuk menangkap error

# try:
#     umur = int(input("masukkan umur: "))
#     print(f"umur anda tahun depan ialah {umur+1}")
# except :
#     print("umur yang anda masukkan bukan angka")


try:
    inputan = int(input("masukkan angka:"))
    print(10/inputan)
except ValueError:
    print("angka yang anda masukkan bukan angka")
except ZeroDivisionError:
    print("angka yang anda masukkan tidak boleh nol")