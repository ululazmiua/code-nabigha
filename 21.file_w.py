# mode w
# mode digunakan untuk membuat file
# jika filenya belum ada, maka akan otomatis terbuat
# jika filenya sudah ada, maka akan dihapus dan direset data yang ada ditimpa dengan yang baru

with open("data/bank1.txt", "w") as f:
    f.write("data baru ditambahkan\n")
    f.write("data baru ditambahkan lagi")



