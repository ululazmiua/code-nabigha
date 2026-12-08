# mode x+
# menambahkan kemampuan si mode x untuk bisa baca

with open("data/bank6.txt", "x+") as f:
    f.write("data baru")
    f.seek(0)
    isi = f.read()

print(isi)