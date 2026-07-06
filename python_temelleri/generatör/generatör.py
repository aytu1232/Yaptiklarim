def cube():

    for i in range(5) :
        yield i**3

kupler = cube()
iterator = iter(kupler)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
kupler = cube()
for i in cube():
    print(i)
# try:
#     while True:
#         print(next(kupler))
# except StopIteration:
#     print("sayı limiti")