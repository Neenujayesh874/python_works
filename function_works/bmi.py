def bmi(height_in_cm,weight_in_kg) :

    height_in_m=height_in_cm/100

    result=weight_in_kg/height_in_m**2

    output=round(result,2)

    return output

print(bmi(163,53))