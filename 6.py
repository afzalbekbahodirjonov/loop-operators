while True:
    try:
        son=int(input("Son kiriritng: "))
        if son<=0:
            print("Musbat son kiriting!")
            continue
        for i in range(son+1):
            if i%2!=0:
                print(i)
        break
    except ValueError:
        print("Iltimos son kiriting: ")