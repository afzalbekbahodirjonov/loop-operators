while True:
    try:
        kopaytma = 1
        son=int(input("Son kiriritng: "))
        if son<=0:
            print("Musbat son kiriting!")
            continue
        for i in range(1,son+1):
            kopaytma*=i
        print(kopaytma)
        break
    except ValueError:
        print("Iltimos son kiriting: ")