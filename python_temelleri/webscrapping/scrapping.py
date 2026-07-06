import requests
from bs4 import BeautifulSoup

url = "https://www.imdb.com/chart/toptv/?ref_=nv_tvv_250&view=compact"
cookies = {
    "session-id": "session-id=145-2408504-0746003; session-id-time=2082787201l; ubid-main=132-7153139-8527543; ad-oo=0; ci=eyJhY3QiOiJDUW1OTTRBUW1OTTRBRjRBQkNFTmh2LWdBQUFBQUFBQUFCYWdBQVFBQUFBZ0FBQUEiLCJnY3QiOiJDUW1OTTRBUW1OTTRBRjRBQkNFTkNnRmdBQUFBQUFBQUFCYWdBQVFBQUFBZ0FBRmdvQU1BQVFmUUNRQVlBQWctZ09nQXdBQkI5QWxBQmdBQ0Q2QlNBREFBRUgwQXdBR0FBSVBvQ2dBTUFBUWZRR0FBWUFBZy1nUUFBd0FCQjlBUUFBTEFBWUFBZy1nQS5JTDR3V2dBRlFBTUFBMEFDb0FHUUFPQUFnZ0JJQUVvQUp3QVZBQXRBQmxBRFFBTlFBY2dBOUFCLUFFS0FJb0FqUUJNQUU0QUtBQVVnQXFBQmRnRENBTVVBYkFCdWdEa0FPWUFmQUFfQUNBQUVJQUlpQVJ3QkhnQ2FBRmFBTGdBYW9BNkFCNGdEOWdJZ0FpSUJFd0NMUUVjQVIwQWt3QktnQ1dnRXdBSndBVHNBcG9CV1FDdkFHS0FNNkFaOEE0UUJ4QUQtQUltQVJxQWowQlJvQ3BRRmhnTFdBWGFBdk1CZTRDX3dHQWdNVUFZc0F5d0Jud0RiUUhBQU9yQWVZQS00Ql9ZRUFRSU5BUWZBak9CSFlDUFFFcXdLWkFXbUF1VUJmRUEuWUFBQUFBQUFBQUEiLCJwdXJwb3NlcyI6W10sInZlbmRvcnMiOltdLCJhZ2VTaWduYWwiOiJBRFVMVCIsImlzR2RwciI6dHJ1ZX0; session-token=KMrfbXG9qi3WBFQFAHvrWqOe6k99ouur+ZiPOLXPOgT8IqwzrwvzcqWRi/+83r50uPa21yt/R6Xo2A5bKWwy6xO07ax85a+KrX2J0pHALj6U88YKukeUkvbxVMA9zmHBf3Jlu0ajKC/fT8saeR7m1QMEitJYx4GFE7PA7UO5iSS+69S8bWmMb1QDT846Ac2gLrcCnRj0F04PoyhAGRytrK7+X4Ddg33N; csm-hit=tb:ER1M3J8J56HTC2A0SVQQ+s-7JF1A9FTYC9H6KVS9HER|1782134718983&t:1782134718983&adb:adblk_no; aws-waf-token=6cef9718-0113-45ef-867e-7cc0d0148181:EQoAjkldRGsPAAAA:whNR61EjDtvJKwjRUlkY+kWwVH2KlG8mRSYRu+thPgvxeSPHBn7RCsYHRja/79s8OlE+CcQiK1UIPzUGxSZpUp/B2MPv/Bn/XNA5lGPUdtiiela6pTN4iTFsYLOANsZ6LFimSE7kK1Z0ASQAcT3eOpNqND9X/rnULwUNvL4YiHs2YYDUYJNsAePU43t003O2Icfykg==",
}
r = requests.get(url)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}

html = requests.get(url, headers=headers,cookies=cookies).content
soup = BeautifulSoup(html,"html.parser")
# liste = soup.find("ul",{"class":"ipc-metadata-list"}).find_all("li",limit =1)
# liste = soup.find("ul", {"class": "ipc-metadata-list"}).find_all("h4", {"class": "ipc-title__text"}, limit=2)

# for item in liste:
#     filmadi = item.text
#     puan = item.text
#     print(filmadi,puan)
    

# liste = soup.find("ul", {"class": "ipc-metadata-list"}).find_all("li",limit=10)

# for item in liste:
#     try:
#         filmadi = item.find("h4",{"class":"ipc-title__text"}).text
#         puan = item.find("span",{"class":"ipc-rating-star--rating"}).text
#         print(filmadi,puan)
#     except Exception :
#         continue



liste = soup.find("ul", {"class": "ipc-metadata-list"}).find_all("li",limit=10)
sayi = 1

for  item in liste:

        filmadi = item.find("h4",{"class":"ipc-title__text"})
        puan = item.find("span",{"class":"ipc-rating-star--rating"})
        if filmadi and puan:
            
            print(f"{sayi}.{filmadi.text} - Puan: {puan.text}")
            sayi +=1
