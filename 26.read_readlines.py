# method pada object file
# read() => digunakan untuk membaca seluruh isi file
# readline() => digunakan untuk membaca satu baris
# readlines() => digunakan untuk membaca seluruh baris di file dan mengembalikan dalam bentuk list

with open("data/bank.txt", "r") as f:
    # print(f.read())
    # print(f.readline(2000))
    isi = f.readlines()
    print(isi)
    print(isi[4])


