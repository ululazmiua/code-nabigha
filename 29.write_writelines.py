# write() => digunakan untuk menulis ke file
# writelines() => digunakan untuk menulis beberapa data ke file

with open("data/bank7.txt" , "w") as f:
    f.write("data baru ditambahkan\n")
    f.writelines(["data baru ditambahkan lagi\n", "data baru ditambahkan lagi lagi\n"])