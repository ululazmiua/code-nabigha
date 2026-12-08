# mode x
# mode x digunakan untuk membuat file yang belum ada
# jika file yang mau dibuat itu sudah ada maka akan error fileExistsError
# mode ini mewajibkan filenya belum ada
# jika filenya sudah ada maka akan error
# ini cocok untuk mencegah adanya file duplikat

with open("data/bank3.txt", "x") as f:
    f.write("data baru")  


