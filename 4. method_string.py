# method string adalah function-function yang bisa digunakan pada data dengan jenis string


# upper() => merubah semua huruf menjadi huruf besar
nama = "daffa KHALIS"
print(nama.upper())

# lower() => merubah semua huruf menjadi huruf kecil
print(nama.lower())

# capitalize() => merubah huruf pertama menjadi huruf besar
print(nama.capitalize())

# title() => merubah huruf pertama setiap kata menjadi huruf besar
print(nama.title())
print("ini merupakan implementasi dari title()".title())


# strip() => menghapus karakter di awal dan akhir
kata = "               azmi                           "
print(f'[{kata}]')
print(f'[{kata.strip()}]')


kata_2 = "!!!!!!!!!!!!!!!!!!#####az!mi@@@@@!!!!!!!!!!!!!!!!!!"
print(f'[{kata_2}]')
print(f'[{kata_2.strip("!#@")}]')


# lstrip() => menghapus karakter di awal
kata_3 = "!!!!####@@@azmi@@@@@!!!R###@@"
print(f'[{kata_3}]')
print(f'[{kata_3.lstrip("!#@")}]')

# rstrip() => menghapus karakter di akhir
kata_4 = "!!!!####@@@azmi@@@@@!!!###@@"
print(f'[{kata_4}]')
print(f'[{kata_4.rstrip("!#@")}]')

# find() => digunakan untuk mencari karakter pada string
# akan mengembalikan nilai -1 jika tidak ditemukan
kata_5 = "azmi"
print(kata_5.find("a"))
print(kata_5.find("z"))
print(kata_5.find("m"))
print(kata_5.find("i"))
print(kata_5.find("o"))

# count() => mengitung karakter berapa kali muncul
# parameter count() itu wajib, jika kita tidak ada maka akan error
kata_6 = "kopi gayo adalah kopi yang enak asli dari aceh"
print(kata_6.count("o"))
print(kata_6.count("a"))
print(kata_6.count("aceh"))
print(kata_6.count("Aceh"))

inputan_pengguna = input("masukkan kalimat apa aja: ")
print(f"jumlah huruf a dari inputan pengguna ada: {inputan_pengguna.count('a')}")