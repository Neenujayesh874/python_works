age=int(input('enter age '))

if age<5 :

    print("free")

elif age in range(5,19) :

    print("Rs.10")

elif age in range(19,61) :

    print("Rs.20")

elif age>60 :

    print("Rs.15")

else :

    print("invalid")

