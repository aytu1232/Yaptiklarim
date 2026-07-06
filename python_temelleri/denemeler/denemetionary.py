# ogrenciler = {}
# number = input()
# name = input()
# surname = input()
# phone = input()

# ogrenciler.update ({
#     number:{
#         "ad":name,
#         "soyad":surname,
#         "telefon":phone
# }})
# number = input()
# name = input()
# surname = input()
# phone = input()

# ogrenciler.update ({
#     number:{
#         "ad":name,
#         "soyad":surname,
#         "telefon":phone
# }})
# number = input()
# name = input()
# surname = input()
# phone = input()

# ogrenciler.update ({
#     number:{
#         "ad":name,
#         "soyad":surname,
#         "telefon":phone
# }})

# ogrno = input("öğrenci numarası giriniz")
# ogrenci = ogrenciler[ogrno]

# print (f"{ogrno} nolu öğrencilinin adı {ogrenci["ad"]} soyadı {ogrenci["soyad"]} telefon no {ogrenci["telefon"]}")

ogrenciler = {}

number = input()
name = input()
surname = input()
phone = input()

ogrenciler.update ({number:{
    "ad":name,
    "soyad":surname,
    "telefon":phone
}})
number = input()
name = input()
surname = input()
phone = input()

ogrenciler.update ({number:{
    "ad":name,
    "soyad":surname,
    "telefon":phone
}})
number = input()
name = input()
surname = input()
phone = input()

ogrenciler.update ({number:{
    "ad":name,
    "soyad":surname,
    "telefon":phone
}})

ogrno = input("öğrenci numarasını giriniz")
ogrenci = ogrenciler[ogrno]
print(f"{ogrno}lu öğrencinin ismi {ogrenci["ad"]} soyadı {ogrenci["soyad"]} telefon numarası {ogrenci["telefon"]}")