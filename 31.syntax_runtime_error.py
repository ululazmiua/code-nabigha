# syntax error
# adalah jenis error yang disebabkan karena kesalahan penulisan syntax
# runtime error
# adalah jenis error yang terjadi ketika progam berjalan


# contoh syntax error


# # lupa titik dua di if
# if 7 > 6
#     print("benar")
# kutip tidak ditutup

# identasi salah
# if 7 > 6:
# print("benar")




# runtime error
# name error
# adalah error yang disebabkan karena variable tidak dideklarasikan

# nama = "azmi"
# print(nma)







# type error
# adalah error yang disebabkan karena tipe data tidak sesuai
# angka = 10
# print("angka" + angka)





# value error
# adalah error yang disebabkan karena nilai yang dimasukkan tidak sesuai
# angka = int("dua")
# print(angka )


# index error
# index error adalah error yang disebabkan karena index yang dimasukkan diluar batas index
# angka = [1,2,3]
# print(angka[3])


# key error
# key error adalah error yang disebabkan karena key yang dimasukkan tidak ada

# siswa = {
#     "nama": "nabigh"
# }

# print(siswa["umur"])
# print(siswa.get("umur"))


# zero division error
# zero division error adalah error yang disebabkan karena pembagian dengan nol

# print(10/0)


# cara menangani error
# cara pertama
a = int(input("masukkan angka pembagi: "))
b = int(input("masukkan angka yang dibagi: "))
if b != 0 :
    print(a/b)
else:
    print("tidak boleh dibagi dengan nol")


# # cara kedua
# b = "df"
# try:
#     print(10/b)
# except ZeroDivisionError:
#     print("tidak boleh dibagi dengan nol")
# except:
#     print("error")


# # except jenis error tertentu
# a = int(input("masukkan angka pembagi: "))
# b = int(input("masukkan angka yang dibagi: "))

# try:
#     print(f"hasil: {a/b}")
# except TypeError:
#     print("angka yang anda masukkan bukan angka")
# except ZeroDivisionError:
#     print("tidak boleh dibagi dengan nol")