hesapA = {
    "ad":"aytuğ kıyıcı",
    "hesapNo":"13245678",
    "bakiye": 3000,
    "ekHesap": 2000
}

hesapB = {
    "ad":"meryem",
    "hesapNo":"15247678",
    "bakiye": 9000,
    "ekHesap":5000
}

def paraCek(hesap,miktar):
    print(f"merhaba {hesapA["ad"]}")

    if (hesap["bakiye"] >= miktar):
        hesap["bakiye"] -= miktar
        print("paranızı alabilirsiniz")
        bakiyeSorgula(hesap)
    else :
        toplam = hesap["bakiye"] + hesap["ekHesap"]
        if (toplam >= miktar):
            ekHesapKullanimi = input("ek hesap kullanılsın mı e/h ")
            
            if ekHesapKullanimi == "e":
                ekhesapkullanıcakmiktar = miktar - hesap["bakiye"]
                hesap["bakiye"] = 0
                hesap["ekHesap"] -= ekhesapkullanıcakmiktar
                print("paranızı alabilirsiniz.")
                kalan = toplam - miktar
                print(f"kalan paranız {kalan} ")
            elif ekHesapKullanimi == "e" or "h":
                print("lütfen e veya h olarak cevaplayın.")
            else :
                print(f"{hesap["hesapNo"]} no lu hesabınızda {hesap["bakiye"]} bulunmaktadır.")
        
        else :
            print(f"hesabınızda bakiye {hesap["bakiye"]} ve ekhesap {hesap["ekHesap"]} miktarı yetersiz")
def bakiyeSorgula(hesap):
    print(f"{hesap["hesapNo"]} nolu hesabınızda {hesap["bakiye"]} TL bulunmaktadır")       


paraCek(hesapA,3000)
paraCek(hesapA,1000)

print(hesapA)
print("*****************")


