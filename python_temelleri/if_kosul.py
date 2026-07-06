# x = int(input("x girin : "))

# y = int(input("y girin : "))

# if x > y :
#     print("x y den büyük")
# elif x == y :
#     print(" x y eşit")
# else :
#     print("y x den büyük")
#############################################
# isim =  input(" isminiz : ")
# yas = int(input("yaş : "))
# egitim = input("eğitiyim düzeyi : ")

# if yas >= 18 :
#     if egitim == "lise" or egitim == "üniversite" :
#         print (f"bay {isim} ehliyet almaya uygunsunuz.")
#     else :
#             print ("ehliyet icin lise veya daha üstü düzey eğitime ihtiyacınız vardır.")
# else :
#     print ("yaşınız ehliyet almaya uygun değildir.")
#############################################
# not1 = int(input("not1"))
# not2 = int(input("not2"))
# sozlü = int(input("sözlü"))

# ort = (not1 + not2)/2 + sozlü*0.1
# if ort >= 40 :
#     if ort >= 80 :
#         print (f"{ort} 4")
#     elif 60 <= ort < 80 :
#         print(f"{ort} 3")
#     elif 40 <= ort < 60 :
#         print(f"{ort}2")
# else :
#     print (f"{ort}1")
###########################################
import datetime
tarih = input("Aracın giriş tarihi (gg/aa/yyyy): ")

tarih = datetime.datetime.strptime(tarih, "%d/%m/%Y")

simdi = datetime.datetime.today()

fark = simdi - tarih
bakım = fark.days

if 365*0 <= bakım < 365*1 :
    print("1.bakım yılı")
elif 365*1 <= bakım < 365*2 :
    print("2.bakım yılı")
elif 365*2 <= bakım < 365*3 :
    print ("3.bakım yılı")
else :
    print ("4 ve üstü bakım yılı")
