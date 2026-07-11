matn=input("Matn kiriting: ")
sozlar=matn.split()
eng_uzun=""
for i in sozlar:
    if i.isalpha() and len(i)>len(eng_uzun):
        eng_uzun=i
if eng_uzun:
    print("Matndagi eng uzun soz:",eng_uzun)
else:
    print("Soz topilmadi")

