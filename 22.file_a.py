# mode a
# mode a adalah append 
# jika file belum ada, maka akan otomatis terbuat
# jika file sudah ada, maka akan ditambahkan data baru di akhir file


with open("data/bank2.txt", "a") as f :
    f.write("\ndata baru ditambahkan sekali")