# if else adalah percabangan di bahasa pemrograman
# if akan dieksekusi jika kondisinya memenuhi
# else akan dieksekusi jika kondisi if tidak memenuhi

# untuk pengecekan kita bisa pakai 
#  == untuk sama dengan
#9  != untuk tidak sama dengan
#  > untuk lebih besar dari
#  < untuk lebih kecil dari
#  >= untuk lebih besar sama dengan
#  <= untuk lebih kecil sama dengan


nilai = 55

if nilai >= 90:
    print("lulus")
else:
    print("tidak lulus")


nilai = input("berapa nilainya: ")
nilai = int(nilai) # untuk mengubah string menjadi integer

if nilai >= 90:
    print("A")
elif nilai >= 80:
    print("B")
elif nilai > 70:
    print("C")
else:
    print("D")







