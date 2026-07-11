while True:
    try:
        n = int(input("Son kriting: "))
        if n<2:
            print("2 dan katta son kirit")
            continue
        for son in range(2, n + 1):
            tub = True
            for i in range(2, int(son ** 0.5) + 1):
                if son % i == 0:
                    tub = False
                    break
            if tub:
                print(son, end=" ")
        break
    except ValueError:
        print("Xato Faqat son kiriting")



