# function dengan return itu merupakan function yang mengembalikan nilai / yang menyimpan nilai
# return itu digunakan untuk mengembalikan nilai dari function
# jikalau function tidak memiliki return maka function tersebut akan mengembalikan nilai None


def luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    print(f"operasi sudah selesai")
    return luas # artinya dia menyimpan nilai luas / mengembalikan nilai variable luas


hasil = luas_persegi_panjang(10, 30) # hasil = 300
print(hasil)