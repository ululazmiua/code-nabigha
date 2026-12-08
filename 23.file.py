# file
# file adalah tempat untuk menyimpan data
# file bisa di buka dengan bantuan function open()
# function open() memiliki 2 parameter
# parameter pertama itu adalah nama file
# parameter kedua itu adalah mode
# mode itu adalah cara membuka file

f = open("data/catatan.txt", "r") # r = read
isi = f.read() # membaca seluruh isi file 
print(isi)

f.close() # menutup file



# with
# baca file dan akan otomatis ketutup
with open("data/catatan.txt", "r") as file:
    isi = file.read()   
    print(isi)