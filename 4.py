while True:
    try:
        oy=int(input("Oy raqamini kiriting:(1-12) "))
        if oy<1 or oy>12:
            print("1 dan 12 gacha oy kiriting (musbat): ")
            continue
        if oy>=3 and oy<=5:
            print("Bahor fasli")
        elif oy>=6 and oy<=8:
            print("Yoz fasli")
        elif oy>=9 and oy<=11:
            print("Kuz fasli")
        else:
            print("Qish fasli")
        break
    except ValueError:
        print("Oy raqami kiritmadiz!")