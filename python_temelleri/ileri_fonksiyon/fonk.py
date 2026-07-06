# def factorial(number):
#     if not isinstance(number, int):
#         raise TypeError("Sayı girilmeli.")
#         return

#     if number < 0:
#         raise ValueError("Negatif sayı girilemez.")
#         return
#     def inner_factorial(number):
#         if number <=1:
#             return 1
#         return number * inner_factorial(number-1)
#     return inner_factorial(number)

# try:
#     print (factorial("2"))
# except Exception as ex :
#     print(ex)

# def usalma(number):
#     def inner(power):
#         return number ** power
    
#     return inner

# two = usalma(2)


# print(two(3))


# def number(number):
#     def inner (power):
#         return number ** power
#     return inner

# sayi = number(2)
# print(sayi(3))

# def yetki_sorgular(page):
#     def inner (yetki):
#         if yetki == "admin":
#             return "{0} rolü {1} sayfasına ulaşabilir.".format(yetki,page)
#         else:
#             return "{0} rolü {1} sayfasına ulaşamaz.".format(yetki,page)
#     return inner

# kullanici = yetki_sorgular("kalite")

# print(kullanici("admin"))
# print(kullanici("amdin"))

# def sayi(sayi):
#     def inner(üssü):
#         return sayi ** üssü
#     return inner

# a = sayi(3)
# print(a(3))

# def islem(secim):
    
#     def toplama(*args):
#         toplam = 0 
#         for i in args:
#             toplam += i
#         return toplam
#     def carpma(*args):
#         carpim = 1
#         for i in args:
#             carpim *= i
#         return carpim
#     if secim.upper() == "TOPLAMA":
#         return toplama
#     elif secim.upper() == "CARPMA":
#         return carpma

# toplama = islem("toplama")

# print(toplama(1,2,3,4,5))

# carpma = islem("carpma")

# print(carpma(1,2,3,4,5))

# def toplama(sayi1,sayi2):
#     return sayi1 + sayi2
# def cikarma (sayi1,sayi2):
#     return sayi1-sayi2
# def carpma (sayi1,sayi2):
#     return sayi1*sayi2    
# def bölme(sayi1,sayi2):
#     return sayi1/sayi2

# def islemler(f1,f2,f3,f4,istek):
#     if istek in ("toplama","cikarma","carpma","bölme") :
#         b = int(input("sayi 1:"))
#         c = int(input("sayi 2:"))
#     else:
#         print("yanlış girdi")
        
#     if istek == "toplama":
#         print(f1(b,c))
#     elif istek == "cikarma":
#         print(f2(b,c))
#     elif istek == "carpma":
#         print(f3(b,c))
#     elif istek == "bölme":
#         print(f4(b,c))

    
# a = input("toplama - cikarma - carpma - bölme ")

# islemler(toplama,cikarma,carpma,bölme,a)




# def my_decoratör(func):
#     def wrapper(a):
#         print("önceki")
#         func(a)
#         print("sonraki")
#     return wrapper

# @my_decoratör
# def sayHelo(a):
#     print(f"helo {a}")

# sayHelo("aytu")





import math
import time
def calculate_time(func):
    def inner(*args,**kwargs):
        start = time.time()
        time.sleep(1)
        
        func(*args,**kwargs)

        finish =time.time()
        print("fonksiyon"+func.__name__+str(finish-start)+"saniye sürdü.")
    return inner
@calculate_time        
def usalma(a,b):

    print(math.pow(a,b))

@calculate_time
def faktoriyel(num):

    print(math.factorial(num))

usalma(2,3)
faktoriyel(4)



# def fonksiyon(sayi):
#     if not isinstance(sayi,int):
#         raise ValueError("sayı girilmeli")
#         return
#     if sayi <0 :
#         raise TypeError("negatif olamaz")
#         return
#     def inner(sayi):
#         if sayi <= 1:
#             return 1
        
#         return sayi * inner(sayi-1)
#     return inner(sayi)
# try:
#     print(fonksiyon(0))
# except Exception as ex :
#     print(ex)



# import os
# for dosya in os.listdir():
#     if dosya.endswith(".py"):
#         print(dosya)