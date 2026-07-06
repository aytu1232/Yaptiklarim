import json
import os
class User:
    def __init__(self,username,password,email):
        self.username = username
        self.password = password
        self.email = email
        

class UserRepository:
    def __init__(self):
        self.users = []
        self.isLoggedin = False
        self.currentUser = {}
        #load from json file
        self.loadUsers()
    def loadUsers(self):
        if os.path.exists("users.json"):
            with open("users.json","r",encoding="utf=8") as file:
                users = json.load(file)
                for i in users:
                    newUser = User(username = i["username"],
                                   password=i["password"],
                                   email=i["email"])
                    self.users.append(newUser)
            print(self.users)
    def register(self,user:User):
        self.users.append(user)
        self.savetoFile()
        print("kullanıcı oluşturuldu")
    def login(self, username, password):
        for user in self.users:
            if user.username == username and user.password == password:
                self.isLoggedin = True
                self.currentUser = user
                print("login oldu")
                return
        print("id veya şifre yanlış")
    def logout(self):
        if self.isLoggedin:
            self.isLoggedin = False
            self.currentUser = {}
            print("cıkıs yapıldı.")
        else:
            print("cıkış yapmak icin bir hesapta olmanız gerekmektedir.")
    def identity(self):
        if self.isLoggedin:
            print(f"username {self.currentUser.username} ")
        else:
            print("giriş yapılmadı.")
        
                
    def savetoFile(self):
        users = []

        for user in self.users:
            users.append(user.__dict__)

        with open("users.json", "w", encoding="utf-8") as file:
            json.dump(users, file, ensure_ascii=False, indent=4)

repository = UserRepository()

while True:
    print("Menü".center(50,"*"))
    secim = input("1-register \n2-login \n3-logout \n4-hesap \n5-cikiş \n")
    if secim == "5":
        break
    else:
        if secim =="1":
            username = input("username:")
            password = input("password:")
            email = input("email:")

            user = User(username=username,password=password,email=email)
            repository.register(user)
            print(repository.users)
        elif secim == "2":
            if repository.isLoggedin:
                print("zaten login oldunuz")
            else:
                username = input("username : ")
                password = input("password : ")

                repository.login(username,password)
        elif secim == "3":
            repository.logout()
        elif secim == "4":
            repository.identity()
        else:
            print("1 ve 4 arasında sayı girin.")