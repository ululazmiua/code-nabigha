# else dan finaly
# else akan dieksekusi jika try berhasil tanpa error, tapi jika error maka tidak akan dieksekusi
# finally akan dieksekusi selalu, baik error atau tidak error

try:
    angka = int(input("masukkan angka: "))

except ValueError:
    print("angka yang anda masukkan bukan angka")

else:
    print(10/angka)

finally:
    print("program selesai")