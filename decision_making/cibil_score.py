cibil_score=int(input("enter cibil score:"))

if cibil_score in range(300,550) :

    print("poor")

elif cibil_score in range(550,650) :

    print("average")

elif cibil_score in range(650,750) :

    print("good")

elif cibil_score in range(750,901) :

    print("excellent")

else :

    print("invalid")


