import random
a = random.randint(1, 20)
print("Men 1 den 20 ga shekem 1 san oyladim.")
while True:
    b = int(input("oylagan sandi jazin: "))
    if b < a:
        print("ulken san jazin")
    elif b > a:
        print("kishi san jazin")
    else:
        print("taptiniz")
        break 
