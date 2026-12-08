# in
# in digunakan untuk mengecek apakah suatu data ada atau tidak di dalam list
# bernilai True jika datanya ada
# bernilai False jika datanya tidak ada

buah = ["jeruk", "apel", "jeruk", "mangga"]
# in
coba_cek = "mangga" in buah # harus persis sama
print(coba_cek)


# count
# count digunakan untuk menghitung berapa jumlah kemunculan suatu data di list

buah = ["jeruk", "apel", "jeruk", "mangga"]
print(buah.count("jeruk"))


# index
# index() digunakan untuk mencari index suatu data di list
buah = ["jeruk", "apel", "jeruk", "mangga"]
print(buah.index("mangga"))