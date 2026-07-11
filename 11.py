while True:
    satr=input("Satr kiriting: ")
    if satr=="":
        print("To'gri soz kiriting!")
        continue
    count=0
    for i in satr:
        if i.isalpha() and i>='A' and i<="Z":
            count+=1
    print(f"Katta harflar soni {count} ta")
    break
