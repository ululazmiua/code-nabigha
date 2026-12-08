# while loop => perulangan berdasarkan kondisi
# while loop akan dieksekusi selama kondisinya memenuhi
# while loop akan berhenti ketika kondisinya tidak memenuhi

hitung = 0

while hitung < 5:
    print(hitung)
    hitung = hitung + 1


# infinite loop
# perulangan tak terhingga

# n = 1
# while n < 10:
#     print(n)


# contoh implementasi password

kata_sandi = "Nabigha"
kata = ""

while kata != kata_sandi:
    kata = input("masukkan kata sandi: ")

print("kata sandi benar")
print("login berhasil")


for i in range(1, 21):
    if i % 2 == 0:
        print(f"{i} merupakan bilangan genap")
    else:
        print(f"{i} merupakan bilangan ganjil")