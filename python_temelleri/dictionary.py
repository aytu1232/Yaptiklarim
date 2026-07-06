# ogrenciler = {
#     "123" : {
#         "ad" : "ali" ,
#         "soyad" : "yılmaz" ,
#         "telefon" : "532 000 00 01"
#     },
#         "125":{
#         "ad" : "can",
#         "soyad" : "korkmaz",
#         "telefon" : "532 000 00 02"
#     }, # type: ignore
#         "128" : {
#         "ad" : "volkan",
#         "soyad" : "yükselen",
#         "telefon" : "532 000 00 03"
#     }, 
# }

# print (ogrenciler["128"]["telefon"])
ogrenciler = {}

number = input()
name = input()
surname = input()
phone = input()

# ogrenciler[number] = {
#     "ad": name,
#     "soyad":surname,
#     "telefon":phone,
# }
ogrenciler.update({
    number:{
        "ad":name,
        "soyad":surname,
        "telefon":phone,
    }
})

number = input()
name = input()
surname = input()
phone = input()

ogrenciler.update({
    number:{
        "ad":name,
        "soyad":surname,
        "telefon":phone,
    }
})

number = input()
name = input()
surname = input()
phone = input()
ogrenciler.update({
    number:{
        "ad":name,
        "soyad":surname,
        "telefon":phone,
    }
})

number = input()
name = input()
surname = input()
phone = input()
ogrenciler.update({
    number:{
        "ad":name,
        "soyad":surname,
        "telefon":phone,
    }
})

print(ogrenciler)

ogrno=input("öğrenci no:")
ogrenci = ogrenciler[ogrno]

print(f"aradığınız {ogrno} nolu öğrencinin adı {ogrenci["ad"]} soyadı {ogrenci["soyad"]} ve telefon numarası {ogrenci["telefon"]}")
