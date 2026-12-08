# loop
# for loop => digunakan untuk melakukan perulangan dengan jumlah yang jelas

# range(stop) 
for i in range(1000):
    print(i)
    print("Hello world")

# range(start, stop)
for i in range(1, 11):
    print(i)


# range(start, stop, step)
for i in range(1, 11, 2):
    print(i)


# contoh implementasi for loop
total = 0

for i in range(1, 6):
    total = total + i

print(f"totalnya adalah {total}")


# for-string
for karakter in "edugenzi keren":
    print(karakter)


# for-string untuk hitung karakater
kata = "banana"
jumlah = 0

for karakter in kata:
    if karakter == "a":
        jumlah = jumlah + 1

print(f"jumlah huruf a ada {jumlah}")