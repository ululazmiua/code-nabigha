# insert(index, data)
# digunakan untuk menyisipkan data pada index tertentu

hewan = ["kucing", "harimau", "singa", "kelinci"]

print(hewan)
hewan.insert(2, "kura-kura")
print(hewan)


# extend(list)
# digunakan untuk menggabungkan 2 buah list

merk_mobil = ["toyota", "mazda", "honda"]

print(merk_mobil)
merk_mobil_high_class = ['ferrari', "mercedes", "bmw"]
print(merk_mobil_high_class)

merk_mobil.extend(merk_mobil_high_class) # digabung 2 buah list
print(merk_mobil)


# remove(data)
# digunakan untuk menghapus data yang pertama ketemu di dalam list
merk_mobil = ["toyota", "mazda", "honda", "mazda"]

print(merk_mobil)
merk_mobil.remove("mazda")
print(merk_mobil)

# pop(index)
# akan menghapus data yang paling akhir di list
# jika index kita sertakan, maka yang dihapus ialah data pada index tersebut
# pop akan mengembalikan data yang dihapus

merk_mobil = ["toyota", "mazda", "honda", "mazda"]

print(merk_mobil)
yang_dihapus = merk_mobil.pop()
print(f"data yang dihapus : {yang_dihapus}")
print(merk_mobil)

yang_dihapus2 = merk_mobil.pop(1)
print(merk_mobil)
print(f"data yang dihapus : {yang_dihapus2}")


# del list[index]
# bakalan menghapus data pada index tertentu

merk_mobil = ["toyota", "mazda", "honda", "mazda"]
print(merk_mobil)

del merk_mobil[2]
print(merk_mobil)


# clear()
# digunakan untuk menghapus seluruh isi pada list

merk_mobil = ["toyota", "mazda", "honda", "mazda"]
print(merk_mobil)

merk_mobil.clear()
print(merk_mobil)

# float = > bilangan desimal 3.14


for i in range(5):
    print(i)

for i in "azmi":
    print(i)

# for list
# perulangan untuk tiap data pada list

merk_mobil = ["toyota", "mazda", "honda", "mazda"]
for i in merk_mobil:
    print(i)


# len
# len itu digunakna untuk menghitung jumlah data pada list
merk_mobil = ["toyota", "mazda", "honda", "mazda", "toyota", "mazda", "honda", "mazda", "toyota", "mazda", "honda", "mazda", "toyota", "mazda", "honda", "mazda"]
print(len(merk_mobil)) # len() => menghitung jumlah data di dalam list

for i in range(len(merk_mobil)):
    print(i) 
    print(merk_mobil[i]) 


# function didalam list
# len => digunakan untuk menghitung jumlah data di dalam list
# max => digunakan untuk menghitung nilai terbesar di dalam list
# min => digunakan untuk menghitung nilai terkecil di dalam list
# sum => digunakan untuk menjumlahkan seluruh data di dalam list

angka = [1, 4, 6, 5, 2, 3, 1, 10, 9, 8]
print(len(angka)) 
print(max(angka))
print(min(angka))
print(sum(angka))
angka.sort(reverse=True)
print(f"ini angka yang udah di sort {angka}")

huruf = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
print(len(huruf))
print(max(huruf))
print(min(huruf))
# print(sum(huruf)) # error karena bukan angka 
huruf.sort(reverse=True)
print(f"ini huruf yang udah di sort {huruf}")


# reverse
# digunakan untuk membalik urutan data di dalam list (dari belakang sampai ke depan)
angka = [30, 10, 20, 40]
angka.reverse()
print(angka)

