while True:
    email=input("Email kiriting: ")
    if email=="":
        print("Email bo'sh bo'lmasligi kerak")
        continue
    if email.isdigit():
        print("Email faqat raqam bo'lmasligi kerak")
        continue
    if email.startswith("@"):
        print("email @ bilan boshlanmasligi kerak")
        continue
    if email.endswith("@"):
        print("email @ bilan tugamasligi kerak")
        continue
    if email.rfind("@")==-1:
        print("Email hato")
        continue
    print("Email to'gri kiritildi:")
    break

