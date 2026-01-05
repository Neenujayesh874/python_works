def emi(amount,tenure_in_years,interest_rate) :

    tenure_in_months=tenure_in_years*12

    monthly_interest_rate=interest_rate/(12*100)

    monthly_emi=(amount*monthly_interest_rate*(1+monthly_interest_rate)**tenure_in_months)/((1+monthly_interest_rate)**tenure_in_months-1)

    result=round(monthly_emi,0)

    return result

print(emi(100000,3,8))




