# try:
#     x = int(input("x: "))
#     y = int(input("y: "))
#     print(x/y)
# except (ZeroDivisionError,ValueError) as e:
#     print("y icin 0 veya harf girilemez.")
#     print(e)

# try:
#     x = int(input("x: "))
#     y = int(input("y: "))
#     print(x/y)
# except Exception as ex:  ---- except exception genel bi hata durumunda kullanılır.
#     print("y icin 0 veya harf girilemez.", ex)
# else:
#     print("herşey yolunda")  
# finally:      -------- garanti calışır
#     print("try except sonlandı.")