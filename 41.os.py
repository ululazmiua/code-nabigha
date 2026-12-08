import os
# library os menyediakan berbagai fungsi untuk berinteraksi dengan sistem operasi, seperti mengelola file dan direktori dan sebagainya

# print(os.getcwd()) # menampilkan direktori saat ini



# file = os.path.splitext("hack.py") # memisahkan nama file dan ekstensi file
# print(file[1]) # menampilkan hasil pemisahan nama file dan ekstensi file


# nama_file = input("Masukkan nama file: ") # meminta input nama file dari pengguna
# if os.path.splitext(nama_file)[1] == ".py": # memeriksa apakah ekstensi file adalah .py
#     print("File yang dimasukkan adalah file Python, DITOLAK HACK") # jika ya, menampilkan pesan
# else:
#     print("File yang dimasukkan DITERIMA")


# makedirs => digunakan untuk membuat folder baru
os.makedirs("tes/tes2/tes3", exist_ok=True)

print(os.path.exists("tes/main.py"))  # untuk mengecek apakah folder/file ada atau tidak, true jika ada, false jika tidak ada


# listdir => digunkan untuk melihat struktur directorinya
print(os.listdir("organization"))
directory = os.listdir("organization")
for file in directory:
    if file == "alat.py":
        print("ketemu")
 

# # basename() => digunakan untuk mendapatkan nama file dari sebuah path
# path = "c:/user/home/user/Documents/hack.py"
# print(os.path.basename(path)) # menampilkan nama file dari path

# # getsize() => digunakan untuk mendapatkan ukuran file dalam byte
# print(os.path.getsize("./1. print.py"))


# os.makedirs("tes", exist_ok=True) # membuat direktori baru dengan nama "tes" jika belum ada
# # exist_ok=True => jika direktori sudah ada, tidak akan menimbulkan error

# # listdir() => digunakan untuk mendapatkan daftar file dan direktori dalam sebuah direktori
# print(os.listdir("./organization/"))



# # rename() => digunakan untuk mengganti nama file atau direktori
# # remove() => digunakan untuk menghapus file
# with open("./laporan/a.txt", "w") as f:
#     f.write("ini adalah file a.txt") # membuat file a.txt dan menulis teks ke dalamnya

# print(os.listdir("./laporan/")) # menampilkan daftar file dan direktori dalam direktori laporan
# os.rename("./laporan/a.txt", "./laporan/b.txt") # mengganti nama file a.txt menjadi b.txt
# print(os.listdir("./laporan/")) # menampilkan daftar file dan direktori dalam direktori laporan


# os.remove("./laporan/b.txt") # menghapus file b.txt
