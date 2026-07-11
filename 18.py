while True:
    matn = input("Matn kiriting: ")
    if matn == "":
        print("Matn bo‘sh bo‘lmasligi kerak!")
        continue
    if any(i.isdigit() for i in matn):
        print("Matnda raqam bo‘lmasligi kerak!")
        continue
    print(matn.title())
    break



