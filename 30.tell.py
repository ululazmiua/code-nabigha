# tell() => digunakna untuk mengetahui posisi pointer di file

with open("data/bank.txt", "r+") as f:
    print(f.tell())
    f.write("data baru ditambahkan\n")
    print(f.tell())