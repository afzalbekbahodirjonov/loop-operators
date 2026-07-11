while True:
    try:
        son1=float(input("1-sonni kiriting: "))
        son2=int(input("2-sonni kiriting: "))
        amal=float("Amal kiriting: (+, -, *, /)")
        if amal=="+":
            print("Natija=",son1+son2)
        elif amal=="-":
            print("Natija=",son1-son2)
        elif amal == "*":
            print("Natija=", son1*son2)
        elif amal=="/":
            if son2==0:
                print("Sonni 0 ga bo'lish mumkin emas")
            else:
                print("Natija=",son1/son2)
        else:
            print("Noto'gri amal kiritildi")
        break
    except ValueError:
        print("Iltimos son kiriting: ")

