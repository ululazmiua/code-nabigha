import json # memanggil module json


teks = '{"nama": "azmi", "umur": 20, "mata pelajaran": ["matematika", "fisika", "kimia"]}'
print(type(teks))

# mengubah teks ke dalam bentuk dictionary
data = json.loads(teks) # loads() digunakan untuk mengubah teks ke dalam bentuk dictionary
print(data)
print(type(data))
print(data["umur"])
print(data["mata pelajaran"][1])



# konversi dari dictionary ke json
data = {
    "nama": "azmi",
    "umur": 20,
    'mata pelajaran': ["matematika", "fisika", "kimia"],
    "menikah" : False,
    "anak" : None
}

data_json = json.dumps(data, indent=4, sort_keys=False) # dumps() digunakan untuk mengubah dictionary ke dalam bentuk json
print(data_json)
print(type(data_json))



nama = {"ulul", "azmi", "tahirah"}
print(type(nama))


