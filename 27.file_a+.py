# mode a+
# menambah kemampuan si mode a untuk bisa membaca isi filenya itu

with open("data/bank4.txt" , "a+") as f:
    f.write("data baru ditambahkan\n")
    f.seek(0) # menggeser pointer ke awal
    isi = f.read()

print(isi)