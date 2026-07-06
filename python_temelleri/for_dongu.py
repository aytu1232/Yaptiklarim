# numbers = [4,6,2,1,8]

# for a in numbers :
#     print(a)

# names = ["aytu","meryem","aşkım"]
# birlestir = []
# for a in range(len(names)) :
#     if a >= 1 :
#         birlestir.append(names[a])
#     print(names[a])
# print("bir tanem ",birlestir)


# tuple = [(1,2),(2,3),(3,4),(4,5),(5,6)]

# for a,b in tuple :
#     print(a,b)

# d  = {"k1":1,"k2":2,"k3":3}

# for key,value in d.items() :
#     print(key,value)

# sayilar = [1,3,5,7,9,12,19,21]
# kat=[]
# tek=[]
# toplam = 0
# # for a in sayilar :
# #     if a%3 == 0 :
        
# #         kat.append(a)
# for a in range(len(sayilar) ) :
#     toplam +=sayilar[a]
#     sayı =sayilar[a]   
#     if sayı%3==0 :
#         kat.append(sayı)        
#     if  sayı%2 != 0 :
#         tek.append(sayı)
# print("3'ün katları:",kat)
# print("toplam:",toplam)
# print("tek sayılar:",tek)

# sehirler = ["kocaeli","istanbul","ankara","izmir","rize"]
# karakter = []
# for a in sehirler :
#     if len(a) <= 5:
#         karakter.append(a)
# for a in range(len(sehirler)):
#     print(sehirler[a])
    
#     if len(sehirler[a]) <= 5 :
#          karakter.append(sehirler[a])

# print(karakter)

urunler = [
    {"name":"samsung s6","price":"3000"},
    {"name":"samsung s7","price":"4000"},
    {"name":"samsung s8","price":"5000"},
    {"name":"samsung s9","price":"6000"},
    {"name":"samsung s10","price":"7000"}
]
toplam = 0
fiyat =[]
for urun in urunler :
    toplam += int(urun["price"])
    if int(urun["price"]) <= 5000 :
        fiyat.append(urun)
print(toplam)
print(fiyat)