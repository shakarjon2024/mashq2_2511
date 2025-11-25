# 1 - misol
matn = input("So‘z yoki matn kiriting: ")

for i in range(len(matn)):
    print(f"{i+1} - {matn[i]}")


# 2 - misol
ism = input("Ism kiriting: ")

if len(ism) <= 2:
    print(ism)
else:
    birinchi = ism[0]
    oxirgi = ism[-1]
    orta = "X" * (len(ism) - 2)
    print(birinchi + orta + oxirgi)


# 3 - misol
my_tuple = ("a", "b", "c", "d")

yangi_tuple = tuple((i, my_tuple[i]) for i in range(len(my_tuple)))

print(yangi_tuple)



# 4 - misol
animals = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}

hayvon = input("Hayvon nomini kiriting: ")

if hayvon in animals:
    print(animals[hayvon])
else:
    print("Bunday hayvon bazada yo‘q")








