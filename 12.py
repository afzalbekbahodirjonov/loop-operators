while True:
    satr=input("Mant kiriting: ")
    if satr == "":
        print("To'gri soz kiriting!")
        continue
    count=0
    s=" "
    for i in satr:
        if i==s:
            count+=1
    print(f"Bo'sh harflar soni {count} ta")
    break
