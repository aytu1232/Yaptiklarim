# email = "email@aytu.com"
# password ="aytu2001."


# girilenemail = input(" email:")
# girilenpassword = input ("pasaport")

# isemail = (girilenemail == email.lower())
# ispassword = (girilenpassword == password)

# print (f"girilen sifre :{isemail} girilen password {ispassword}")

x = 6 
hak = 5
devam = "e"
result =  5 < x < 10

print(result)
#and ikiside 1 olmalı pozitif icin
result = x>5 and x<10
result = ( hak > 0 ) and ( devam == "e")
print (result)
#or ikisinden birisi 1 olsa yeterli pozitif icin
result = x<4 or x>6
print(result)
result = x<2 or (devam=="e")
print(result)