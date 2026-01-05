P=int(input("Enter principal amount: "))

annual_interest_rate_percentage=int(input("Enter annual interest rate: "))   

R=annual_interest_rate_percentage/(12*100)

N=int(input("Enter tenure in months: "))

emi_amount=((P*R)*(1+R)**N)/((1+R)**N-1)

print("Rs.",emi_amount)