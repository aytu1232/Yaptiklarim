# Dosya acmak ve oluşturmak icin open() fonksiyonu kullanılır.
# Kullanımı : open(dosya_adi,dosya_erişme_modu)
# dosya_erişme_modu => dosyayı hangi amacla actığımızı belirler

# "w" : (Write) yazma modu. Dosyayı konumda oluşturur.
# file = open("new.txt","w",encoding="utf-8")
# file.write("aytuğ kıyıcı")
# file.close()


# "a" : (append) ekleme . Dosya konumda yoksa oluşturur.
# file = open("newfile.txt","a",encoding="utf-8")
# file.write("aytuğ kıyıcı")
# file.close()

# "x" : (Create) oluşturma. Dosya zatn varsa hata verir.
# file = open("new2.txt","x",encoding="utf-8")

# "r" : (Read) okuma . varsayılan. dosya konumda yoksa hata verir.

# try:
#     file = open("newfile2.txt","r",encoding="utf-8")
# except FileNotFoundError:
#     print("dosya yok")
# finally :
#     print("dosya kapandı.")
#     file.close()


file = open("new.txt","r",encoding="utf-8")

# for i in file:
#     print(i,end="")



content = file.read()
print(content)

file.close