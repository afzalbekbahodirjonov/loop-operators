sonlar =[]
for i in range(1,4):
    while True:
        try:
            son = int(input(f"{i}-sonni kiriting: "))
            sonlar.append(son)
            break
        except ValueError:
            print("Faqat son kiriting!")
print("Eng katta son:",max(sonlar))