# tipe data tuple
# tipe data tuple itu sama sperti list tapi datanya itu di kunci
# tidak bisa diubah, di tambah, di hapus
# akan tetapi bisa diakses
# tuple itu bentuknya (data1, data2, data3, data4, data5, ....)

hari = ("senin", "selasa", "rabu", "kamis", "jumat", "sabtu", "minggu")
print(hari)
print(type(hari))

# hari.pop() #error
# hari[0] = "kucing" #error
# hari.append("tes") #error

print(hari[0])


# for-loop di tuple
for h in hari:
    print(h)