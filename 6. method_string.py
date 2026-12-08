# method string adalah function-function yang bisa digunakan pada data dengan jenis string

# upper()  => digunakan untuk mengubah teks menjadi huruf besar semua
nama = "Afifah tahirah"
print(nama.upper())


# lower() => digunakan untuk mengubah teks menjadi huruf kecil semua
text_2 = 'afifah tahirah DI EDUGENZI'
print(text_2.lower())

# title() => digunakan untuk mengubah huruf pertama setiap kata menjadi huruf besar
text_3 = 'afifah tahirah di edugenzi'
print(text_3.title())

# capitalize() => digunakan untuk mengubah huruf pertama menjadi huruf besar
text_4 = 'afifah tahirah di edugenzi'
print(text_4.capitalize())


# strip() => digunakan untuk menghapus karakter di awal dan akhir
kata = "               azmi                           "
print(f'|{kata}|')
print(f'[{kata.strip()}]')


kata_2 = "!!!!!!!!!!!!!!!!!!#####az!mi@@@@@!!!!!!!!!!!!!!!!!!"
print(f'[{kata_2}]')
print(f'[{kata_2.strip("!#@")}]')


# lstrip() => digunakan untuk menghapus karakter di awal
# rstrip() => digunakan untuk menghapus karakter di akhir

kata_3 = "          azmi         "
print(f'[{kata_3}]')
print(f"[{kata_3.lstrip()}]")

kata_4 = "       azmi          "
print(f'[{kata_4}]')
print(f"[{kata_4.rstrip()}]")


# find() => digunakan untuk mencari lokasi karakter tertentu
# index itu dimulai dari 0
# -1 artinya tidak ditemukan
kata_5 = "ada kebun teh di takengon"
print(kata_5.find("k"))
print(kata_5.find("teh"))
print(kata_5.find("x"))

