while True:
    satr=input("Satr kiriting: ")
    if satr=="":
        print("To'gri soz kiriting!")
        continue
    kichik_harf=True
    for i in satr:
        if i.isalpha() and not (i>='a' and i<'z'):
            kichik_harf=False
            break
    if kichik_harf:
        print("Matn kichjik harflarda: ")
    else:
        print("Matnda katta harf qatnashgan")
    break