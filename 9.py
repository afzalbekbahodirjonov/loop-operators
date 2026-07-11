while True:
    try:
        son=int(input("Musbat son kiriting: "))
        if son<=0:
            print("Musbat son kiriting: ")
            continue
        teskari = 0
        i=son
        while son>0:
            teskari=teskari*10+son%10
            son//=10
        if i==teskari:
            print("Polindrom")
        else:
            print("Polindrom emas")
        break
    except ValueError:
        print("Butun son kriting ")

