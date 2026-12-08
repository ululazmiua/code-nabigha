# dictionary
# dictionary itu adalah tipe data dengan jenis key-value


murid = {"nama": "azmi", "umur": 20, 3: "nonton"}
print(murid)
print(type(murid))

guru = {
    "nama": "azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}
print(guru)

# mengakses data pada dictionary
# untuk mengakses data pada dictionary kita bisa menggunakan key
guru = {
    "nama": "azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}

print(guru["nama"])
print(guru["umur"])
print(guru["mata pelajaran"])
# print(guru["mata"])


# mengakses menggunakan mehtod get()
guru = {
    "nama": "azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}

print(guru.get("nama"))
print(guru.get("sekolah")) # None jika tidak ada
print(guru.get("sekolah", "tidak ada data")) 
print("umur" in guru)


# mengubah data di dictionary
guru = {
    "nama": "azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}

guru["umur"] = 21
guru["mata pelajaran"] = ["matematika", "fisika", "kimia", "biologi"]
print(guru)

# mengupdate data pada dictionary
# mengubah data di dictionary
guru = {
    "nama": "azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}
print(guru)
guru.update({"hobi": "main game"})
print(guru)


# menghapus data pada dictionary
try:
    guru = {
        "nama": "azmi",
        "umur": 20,
        "mata pelajaran": ["matematika", "fisika", "kimia"]
    }
    print(guru)
    hapus = guru.pop("mata pelajaran")
    hapus = guru.pop("mata pelajarann")
    print(guru)

except KeyError:
    print("data tidak ditemukan")

print(guru)


# menghapus data dengan del dan juga clear
# del itu menghapus satu pasangan saja
# clear dia itu bakalan ngehapus semuanya

presiden ={
    "1": "jokowi",
    "2": "prabowo",
    "3": "anies"
}

del presiden["3"]
print(presiden)

presiden.clear()
print(presiden)




# for dictionary
presiden ={
    "1": "jokowi",
    "2": "prabowo",
    "3": "anies"
}

for kunci in presiden:
    print(f"presiden {kunci} adalah {presiden[kunci]}") 


# for key, value in dictionary:
for kunci, nilai in presiden.items():
    print(f"presiden {kunci} adalah {nilai}")

kunci = presiden.keys() # untuk mengakses kunci pada dictionary
print(kunci)
print(list(kunci))

value = presiden.values() # untuk mengakses value pada dictionary
print(value)
print(list(value))