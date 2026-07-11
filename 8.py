while True:
    try:
        sum = 0
        son=int(input("Son kiriritng: "))
        for i in range(son+1):
            sum+=i
        print(sum)
        break
    except ValueError:
        print("Iltimos son kiriting: ")