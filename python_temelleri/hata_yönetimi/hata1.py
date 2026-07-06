# def check_password(psw):
#     import re
#     if len(psw) < 7:
#         raise Exception("parola en az 7 karakter olmalı.")
#     elif not re.search("[a-z]",psw):
#         raise Exception("parola kücük harf icermelidir.")
#     elif not re.search("[A-Z]",psw):
#         raise Exception("parola büyük harf icermelidir.")
    
#     elif not re.search("[0-9]",psw):
#         raise Exception("parola rakam icermelidir.")
#     elif not re.search("[_@$]",psw):
#         raise Exception("parola alpha numeric icermelidir.")
#     elif re.search("\\s",psw):
#         raise Exception("parola boşluk icermemelidir.")
#     else:
#         print("gecerli parola")
# password = "123456aA@7"

# try:
#     check_password(password)
# except Exception as ex :
#     print(ex)
# finally:
#     print("validation tamamlandı.")

# class Person:
    
#     def __init__(self, name , year):
#         if len(name) > 10 :
#             raise Exception("name alanı fazla karakter iceriyor.")
#         else:
#             self.name = name
# kisi = "aliiiiiiiiiiiiiiiiiiiiii"
# try:
#     Person(kisi,1990)    
# except Exception as ex:
#     print(ex)
# finally:
#     print("bitti.")




