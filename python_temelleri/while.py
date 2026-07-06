x = 0 

# while x < 100 :
#     if x %2 !=0:
#         print(f"sayı tek:{x}",x)
#     else :
#         print(f"sayı cift {x}")
#     x += 1
    
# name =""
# while not name.strip():
#     name = input("isminizi giriniz: ")

# print(f"merhaba {name}")

# sayilar = [1,3,5,7,9,12,19,21]
# i = 0
# while (i<len(sayilar)):
#     print(sayilar[i])
#     i +=1

# deger = []
# start = int(input("başlangıc sayısı: "))
# end = int(input("bitiş sayısı"))
# a = start
# while start <= end :
    
#     start +=1
#     if start%3 == 0:
#         deger.append(start)

# print(f"verdiğiniz {a} sayısıyla {end} aralığında ki tek sayılar {deger} ")

# deger = []
# tek = []
# start = int(input("başlangıc sayısı: "))
# end = int(input("bitiş sayısı"))
# a = start
# while start <= end :
#     deger.append(start)
#     start +=1
# for i in deger :
#     if i%3 == 0:
#        tek.append(i) 

# print(f"verdiğiniz {a} sayısıyla {end} aralığında ki tek sayılar {tek} ")

# sayılar = []
# sayı =100
# while sayı > 0 :
#     sayılar.append(sayı)
#     sayı -=1
# print("azalarak şekilde 1-100 arası sayılar ",sayılar)
# urunler = []
# adet = int(input("kac ürün eklemek istiyorsunuz: "))
# i = 0

# while i < adet :
#     name = input("ürün ismi: ")
#     price = input("fiyatı: ")
#     urunler.append({
#         "name": name,
#         "price": price
#     })
#     i +=1

# for urun in urunler :
#     print(f"girilmiş ürünler {urun["name"]} fiyatı : {urun["price"]}")

# import random
# while True :
#     x = random.randint(0,10)
#     hak = 5
#     while hak > 0 :
        
#         a = int(input("1 ile 100 arasında bir sayı giriniz :"))
#         if x == a :
#             print (f"tebrikler tahmin ettiğiniz sayı {a} doğru.")
#             cvp = input("devam etmek ister misiniz")
#             if cvp =="evet":
#                 hak = 5
#                 x = random.randint(1,10)
#                 continue
#             else :
#                 hak = False
#         elif x != a:
#             hak -=1
#     if hak != True:
#         break
#     if hak == 0 :
#         print(f"hakkınız kalmadı kaybettiniz :( doğru sayı {x}")

#         print("tekrar oynamak ister misiniz ? evet-hayır olarak cevap verin")
#     cevap = input("devAM ? (evet/hayır)")
#     if cevap.lower() !="evet" :
#         print ("oyun bitti")
#         break

import random

while True:

    x = random.randint(0,10)
    hak = 5
    kazandi = False

    while hak > 0:

        a = int(input("1 ile 10 arasında bir sayı giriniz : "))

        if x == a:
            print(f"Tebrikler tahmin ettiğiniz sayı {a} doğru.")
            kazandi = True
            break

        else:
            hak -= 1
            print(f"Yanlış tahmin. Kalan hak: {hak}")

    if not kazandi:
        print(f"Hakkınız kalmadı :( Doğru sayı: {x}")

    cevap = input("Tekrar oynamak ister misiniz? (evet/hayır): ")

    if cevap.lower() != "evet":
        print("Oyun bitti")
        break