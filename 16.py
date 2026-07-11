while True:
    parol = input("Parol kiriting: ")
    raqam = False
    if len(parol) >= 8:
        for i in parol:
            if i.isdigit():
                raqam = True
                break
        if raqam:
            print("Kuchli parol")
        else:
            print("Kuchsiz parol")
        break
    else:
        print("Parolda kamida 8 ta belgi va raqam bolishi kerak")