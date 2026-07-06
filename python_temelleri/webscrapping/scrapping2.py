import requests
from bs4 import BeautifulSoup

url = "https://www.n11.com/bilgisayar/dizustu-bilgisayar"

requests.get(url)

headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}

html = requests.get(url, headers=headers ).content
soup = BeautifulSoup(html,"html.parser")
laptob = []
liste = soup.find_all("a", {"class": "product-item"}, limit=10)
# liste = soup.find_all("div",{"class":"searchResultContainer"},limit = 15)
for item in liste :
    link = item.get("href")
    p_name = item.h2.text
    images = item.find("img",{"class":"listing-items-image"}).get("src"or"data-src")
    # price = item.find("div",{"class":"price-area"}).find_all("h3",{"class":"price-currency"})
    price_element = item.find("div", {"class": "price-area"}).find("h3", {"class": "price-currency"})
    price = price_element.text.strip() if price_element else "Fiyat Bulunamadı"
  

    # print(f"Ürün Adı: {p_name}")
    # print(f"Fiyatı  : {price}")
    # print(f"Link    : {link}")
    # print(f"images :{images}")
    # print("-" * 50)
    a = (p_name,price,link,images)
    laptob.append(a)
for laptop in laptob:
    print(f"Ürün Adı: {laptop[0]}")
    print(f"Fiyatı  : {laptop[1]}")
    print(f"Link    : {laptop[2]}")
    print(f"Görsel  : {laptop[3]}")
    print("-" * 50)  # Her ürünün arasına çizgi çeker

# img_elements = item.find_all("img", class_=lambda x: x and "listing-items-" in x)

# images = []
# for img in img_elements:
#     # Bazı sitelerde tembel yükleme (lazy load) nedeniyle gerçek link 'data-src' içinde olabilir.
#     # Önce 'data-src' var mı diye bakıyoruz, yoksa standart 'src'yi alıyoruz.
#     img_url = img.get("data-src") or img.get("src")
#     if img_url:
#         images.append(img_url)

