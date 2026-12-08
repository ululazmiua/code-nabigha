# mode w => write
# digunakan untuk menulis ke file tidak bisa membaca
# jika filenya belum ada maka akan otomatis terbuat
# jika filenya sudah ada maka isinya bakalan ditimpa


with open("data/resep_makanan.txt", "w") as file:
    # file.read() # error karena cuman bisa untuk menulis
    file.write("nasi goreng\n") # \n = enter
    file.write("bakso")