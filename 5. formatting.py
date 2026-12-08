# formatting :6,.2f
# : menandakan format
# 6 menandakan ada 6 space yang disediakan
# .2f menandakan ada 2 angka dibelakang koma
# , untuk memisahkan pertiga angka


# tipe data float / desimal
# 3.14159   => ingat koma di bahasa pemrograman pake titik

pi = 3.14159
print(f"nilai pi adalah {pi:.3f}")
print(f"nilai pi adalah [{pi:10.3f}]")
print(f"nilai pi adalah [{pi:<10.3f}]")

hasil_bagi = 10 / 3

print(f'{hasil_bagi:.2f}')

uang = 1000000
print(f"{uang:,}")