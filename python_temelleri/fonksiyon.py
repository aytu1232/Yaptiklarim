import datetime

# name = input("isminizi girin : ")
# def sayHello(name) :
#    return f"hello {name}"

# msg = sayHello(name)
# print (msg)

# tarih = datetime.datetime.today().year
# kullanici_yas = int(input("doğum yılı :"))
# def yas_hesapla(tarih, kullanici_yas):
#     güncel_yas =  tarih - kullanici_yas
#     emeklilik = 65 - güncel_yas
#     if emeklilik>0 :
#         print(f"emekliliğe daha {emeklilik} yıl gerekiyor.")
#         return
#     elif emeklilik<0:
#         emeklilik = abs(emeklilik)
#         print(f"{emeklilik} senedir emeklisiniz.")
#         return
# yas_hesapla(tarih,kullanici_yas)

# def changename (n):
#     n = "ada"
#     return n
# name = "aytu"
# changename(name)
# print(changename(name))
# print(name)

# sayı1 = int(input("1. sayı : "))
# sayı2 = int(input("2. sayı : "))

# def asal(sayı1,sayı2) : 
#     liste = []
#     asal = []
#     while not sayı1 == sayı2 :
#         liste.append(sayı1)
#         sayı1 += 1
#     for i in liste :
#         if not i%2 == 0 :
#             asal.append(i)
#     return print(asal)        
# asal(sayı1,sayı2)
# sayi1 = int(input("1. sayı : "))
# sayi2 = int(input("2. sayı : "))
# def tek(sayı1,sayı2) : 
#     liste = []
#     for i in range(sayi1,sayi2+1):
        
#         if i%2 == 0 :
#             continue
#         else  :
#             liste.append(i)
#     print(liste)
         
# tek(sayi1,sayi2)



# def asal(sayi1,sayi2) : 
#     asal_liste = []
#     for sayi in range(sayi1,sayi2 + 1):
#         if sayi >1 :
#             asal_mi = True  
#             for i in range(2,sayi):
#                 if sayi % i == 0 :
#                     asal_mi = False
#                     break

#             if asal_mi :
#                 asal_liste.append(sayi)
#     print(asal_liste)        
# asal(sayi1 = int(input("1. sayı : ")),sayi2 = int(input("2. sayı : ")))
# asal(sayi1 = int(input("1. sayı : ")),sayi2 = int(input("2. sayı : ")))

# sayi = int(input("tam bölenleri buluncak sayı : "))
# def tambolenler (sayi):
#     tambolenler = []
#     for i in range(2,sayi+1) :
#         if (sayi%i == 0):
#             tambolenler.append(i)
#     print(tambolenler)
# tambolenler(sayi)

sa = int(input("sa sayısı : "))

def tuna(sa):
    for i in range(sa ):
        print("as")
def emircan(sa):
    for i in range(sa-1):
        print("as")

tuna(sa),
emircan(sa)