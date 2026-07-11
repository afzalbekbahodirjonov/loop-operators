while True:
    try:
        yil=int(input("Yil kiriting: "))
        if yil%4==0 and yil%100!=0 or yil%400==0:
            print("Kiritilgan yil kabisa yili: ")
        else:
            print("Kabisa yil emas: ")
        break
    except ValueError:
        print("Butun son kiriting")
