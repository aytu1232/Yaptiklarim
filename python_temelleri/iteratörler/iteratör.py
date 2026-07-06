# liste = [1,2,3,4,5]

# iterator = iter(liste)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# for i in liste:
#     print(i)

# while True :
#     try:
#         element = next(iterator)
#         print(element)
#     except StopIteration :
#         break

class numaralarim:
    def __init__(self, basla , bitiş):
        self.basla = basla
        self.bitiş = bitiş
    def __iter__(self):
        return self
    def __next__(self):
        if self.basla <= self.bitiş:
            x = self.basla
            self.basla += 1
            return x
        else:
            raise StopIteration
#class cağırıyoruz
a = numaralarim(20,50)
# iter ile atıyoruz listeye
list = iter(a)
# for döngüsü acılımı 
while True :
    try:
        element = next(a)
        print(element)
    except StopIteration :
        break


# a = numaralarim(20,50)
# iterator = iter(a)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# a = numaralarim(20,50)
# for x in a:
#     print(x)
        
