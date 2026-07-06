import re
# liste = ["1","2","5a","10b","Abc","10","50"]
# class Sayısal :
    
#     def __init__(self, liste):
#         sayi = []
#         for i in liste :
            
#             sayi_mi = True
#             for a in i:
#                 print(i)
#                 if re.search("[a-z]",a):
#                     sayi_mi = False
#                     break
#                 elif re.search("[A-Z]",a):
#                     sayi_mi = False
#                     break
                
#             if sayi_mi:
#                 sayi.append(i)
#         print(sayi)                
        

# p = Sayısal(liste)
# print(p)

#-------------------------

# liste = ["1","2","5a","10b","Abc","10","50"]
# class Sayısal :
    
#     def __init__(self, liste):
#         sayi = []
#         for i in liste :
#             if re.search("[A-Z]"and"[a-z]",i):
#                 continue

#             else:
#                 sayi.append(i)
#         print(sayi)                
        

# p = Sayısal(liste)
# print(p)

# a = 1

# while not a == "q":
#     a = input("sayı girin cıkmak icin q ")
#     print("vadaa")
#     try:
#         result = int(a)

#         print(f"sayıdır. girdiğiniz değer {a}")
#     except ValueError:
#         print(f"girdiğiniz {a} değeri sayı olmalı")

# liste = ["1","2","5a","10b","Abc","10","50"]

# for i in liste :
#     try:
#         result = int(i)
#         print(result)
#     except ValueError:
#         continue

# while True :
#     sayi = input("sayı :")
#     if sayi == "q":
#         break
#     try:
#         result = float(sayi)
#         print(f"girdiğiniz sayı {sayi} sayıdır.")
#     except ValueError :
#         print("sayı değil")
#         continue

# while True:
#     sayi = input("sayı: ")
#     if sayi == "q":
#         break
#     try:
#         result = float(sayi)
#         print(f"girdiğiniz sayı {sayi} int değerdir.")
#     except ValueError as ex:
#         print(f"sayı girmediniz {ex}")
#         continue


# liste = []
# while True :
    

#     deger = input("herhangi  değerler girin int olanları ayırsın: ")
#     if deger == "q":
#         break
#     try:
#         result = int(deger)
#         liste.append(deger)
#     except ValueError :
#         continue
# print (liste)
        
liste = []
# def sayi_alma():
#     while True:
#         sayi = input("sayı değerleri girin cıkış icin q tuşla")
#         if sayi == "q":
             
#             break       
#         else:
#             ayikla(sayi)
# def ayikla(sayi):
#         try:
#             sayi = int(sayi)
#             liste.append(sayi)
#         except ValueError:
#             pass
                        
# def degerler_toplam():
#     toplam = 0
#     for i in liste :
        
        
#         toplam += i
#     sayi_gösterme() 
#     print(f"listesinin toplamı {toplam}")       
# def sayi_gösterme():
#     print(liste)

# def giris():
#     while True :
#         a = input("1-değer gir 2-göster 3-topla 4-cık")
#         if a == "1":
#             sayi_alma()
#         elif a == "2":
#             sayi_gösterme()
#         elif a == "3":
#             degerler_toplam()
#         elif a == "4":
#             break
#         else :
#             print("1 ile 4 arasında tuşlayın")
#             continue

# giris()

def factorial(number):
    if not isinstance(number, int):
        raise TypeError("Sayı girilmeli.")
        return

    if number < 0:
        raise ValueError("Negatif sayı girilemez.")
        return
    def inner_factorial(number):
        if number <=1:
            return 1
        return number * inner_factorial(number-1)
    return inner_factorial(number)

try:
    print (factorial("2"))
except Exception as ex :
    print(ex)