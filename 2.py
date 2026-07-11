while True:
    try:
        son=int(input("Son kiriting: "))
        if son%4==0 and son%6==0:
            print("Son 4 ga va 6 ga bo'linadi")
        else:
            print("Son 4 ga va 6 ga bo'linmaydi")
        break
    except ValueError:
        print("Faqat son kiriting: ")
