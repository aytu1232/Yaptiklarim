# sehirler = ["kocaeli","istanbul"]
# plakalar = [41, 34]

# print (plakalar[sehirler.index("istanbul")])

# plakalar = {"kocaeli" : 41,"istabul" :34}
# print(plakalar[("kocaeli")])

# plakalar["ankara"]=6
# print(plakalar)

users = {
    "sadikturan" : {
        "age" : 36 ,
        "email" : "sadik@gmail.com",
        "roles": ["admin","user"],
        "address": "kocaeli",
        "phone" : "123123231"
    },
    "cinarturan" : {
        "age": 26 ,
        "email":"cinar@gmail.com",
        "roles":["user"],
        "address":"ankara",
        "phone":"321321231"
    }
}
print (users["cinarturan"])
print (users["cinarturan"]["age"])
print (users["cinarturan"]["address"])
print (users["cinarturan"]["roles"][0])
print (users["sadikturan"]["roles"][0])