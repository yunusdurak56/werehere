#Age check
user_age=int(input("Lutfen yasinizi giriniz: "))
if user_age < 18:
    print("You are not an adult")
else:
    print("You are an adult")
your_birth_date=int(input("Lutfen dogum yilinizi giriniz: "))
your_age=2025-your_birth_date
print("Yasiniz: ",your_age)


    