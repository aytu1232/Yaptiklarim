message = "Hello there . and also fuck you".split() # --> split fonksiyonu listeye dönüştürür
liste = [1,2,3]
liste2 = [4,5,6]
print (message[0])
print (liste)
print(liste[0])
numbers = liste + liste2
numbers.append(7) # --> listeye ekleme fonksiyonu
print(numbers[2]) # --> listede ki 3. sıraka ki sayıyı yazma
numbers.insert(3,3.5) # --> listede ki istediğimiz sayı vb ekleme
print (numbers)
numbers.pop(3) # --> liste sıradan istedğimizi cıkarma 
print (numbers)
numbers.sort # --> sayısal büyüklüğe göre sıralar