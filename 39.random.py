import random
import pandas

random.seed(78) # mengunci kerandomannya

# random.randint(a, b) => digunakan untuk menghasilkan angka random dalam range a sampai b
# print(random.randint(1, 5))

# random.choice(list) => digunakan untuk menghasilkan elemen random dari sebuah list
buah = ["apel", "jeruk", "mangga", "pisang", "semangka"]
print(random.choice(buah)) 


# random.shuffle(list) => digunakan untuk mengacak urutan elemen di dalam list
buah2 = ["apel", "jeruk", "mangga", "pisang", "semangka"]
print(buah2)
random.shuffle(buah2)
print(buah2)

# random.sample(list, n) => digunakan untuk mengambil n elemen random dari sebuah list
buah3 = ["apel", "jeruk", "mangga", "pisang", "semangka"]
print(random.sample(buah3, 3)) # mengambil 3 elemen random dari list

# # random.choice(list) => digunakan untuk menghasilkan elemen random dari sebuah list
# print(random.choice(buah3)) # mengambil 1 elemen random dari list