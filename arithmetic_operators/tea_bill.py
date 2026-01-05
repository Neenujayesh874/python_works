bill_total=269
head_count=5
tip_amount=20
fuel_charge=600
toll_charge=150

#calculate_individual_split
individual_split=(bill_total+tip_amount+fuel_charge+toll_charge)/head_count

print(individual_split)