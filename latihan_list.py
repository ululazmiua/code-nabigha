nama = []

for i in range(5):
    inputan_nama  = input("masukkan nama: ")
    nama.append(inputan_nama)

# diurutkan dari terkecil ke terbesar
nama.sort() # diurutkan dari terkecil ke terbesar
nama.sort(reverse=True) # diurutkan dari terbesar ke terkecil
print(nama)