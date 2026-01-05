weight_in_kg=int(input("enter weight in kg:"))

height_in_cm=int(input("enter height in cm:"))

height_in_m=height_in_cm/100

bmi=weight_in_kg/(height_in_m**2)

bmi=round(bmi,0)

print(bmi)

if bmi<20  :

    print("underweight")

elif bmi<=25:

    print("normal")

elif bmi<=30 :

    print("overweight")

else :

    print("obese")