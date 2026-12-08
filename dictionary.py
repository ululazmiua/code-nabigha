# dictionary
# dictionary itu adalah tipe data dengan jenis key-value / berpasangan
# key/kunci itu cuman bisa tipe datanya itu string atau integer
# value/nilai itu bisa tipe datanya bisa apa saja

mahasiswa = {
    "nama": "daffa", 
    "npm": 260411101001, 
    2:"khalis", 
    "mk": ["mkpk", "ppl"],
    "alamat": "semarang"
}
print(mahasiswa)

# mengakses data pada dictionary
# untuk mengakses data pada dictionary kita bisa menggunakan key
print(mahasiswa["npm"])
print(mahasiswa["mk"])
print(mahasiswa[2])
# print(mahasiswa["tidak ada"]) # error karena key nya tidak ada di dictionary


# mengakses data menggunakan get()
print(mahasiswa.get("npm"))
print(mahasiswa.get("negara"))
print(mahasiswa.get("kota", "tidak ada kota"))
print("kota" in mahasiswa)


# mengubah data pada dictionary
mahasiswa = {
    "nama" : "daffa",
    "umur" : 10
}

mahasiswa["umur"] = 18
print(mahasiswa)


# menamba data pada dictionary
kucing = {
    "nama": "meong"
}

# cara pertama
print(kucing)
kucing["warna"] = "hitam"
print(kucing)

# cara kedua
kucing.update({"kaki": 4, "umur": 3})
print(kucing)


# menghapus data pada dictionary menggunakan pop
kucing = {
    "nama": "meong",
    "umur": 3
}

print(kucing)
yang_dihapus = kucing.pop("umur")
print(yang_dihapus)
print(kucing)


# menghapus data pada dictionary menggunakan del dan clear
kucing = {
    "nama": "meong",
    "umur": 3
}

print(kucing)
del kucing["nama"]
print(kucing)

kucing.clear()
print(kucing)


# for loop dictionary
# yang dikembalikan itu adalah key
mahasiswa = {
    "nama": "daffa",
    "npm": 260411101001,
    "umur": 20,
    "alamat": "semarang"
}

for kunci in mahasiswa:
    print(kunci, mahasiswa[kunci])


# for loop dictionary 2
mahasiswa = {
    "nama": "daffa",
    "npm": 260411101001,
    "umur": 20,
    "alamat": "semarang"
}

for kunci, nilai in mahasiswa.items():
    print(kunci, nilai)

print(mahasiswa.items())
print(list(mahasiswa.keys()))
print(list(mahasiswa.values()))



# latihan
harga_barang = {
    "mesin cuci": 2000000,
    "laptop": 10000000
}

total = 0
for kunci, nilai in harga_barang.items():
    total = total + nilai # memperbarui nilai total dengan cara ditambah dengan nilai
    # total += nilai


print(f"total: {total:,}")