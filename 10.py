while True:
    satr = input("Satr kiriting: ")
    if satr == "":
        print("To‘g‘ri so‘z kiriting:")
        continue
    unlilar = "aeiou"
    count = 0
    for i in satr.lower():
        if i.isalpha() and i not in unlilar:
            count += 1
    print(f"Undosh harflar {count} ta")
    break
