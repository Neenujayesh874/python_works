file_path="file_operations\\titanic\\dataset.csv"

fr=open(file_path,"r")

#row=fr.readline()

#print(row)

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]

#print(data)


all_p_names=[dic.get("Name")for dic in data]

#print(all_p_names)


# male_count=len([p for p in data if p.get("Sex")=="male"])

# print(male_count)


passenger_count=len(data)

#print(passenger_count)


survived_unsurvived=[p.get("Survived") for p in data]

#print("survived_count=",survived_unsurvived.count("1"))

#print("unsurvived_count=",survived_unsurvived.count("0"))


genders=[p.get("Sex") for p in data]

#print("male count=",genders.count("male"))

#print("female count=",genders.count("female"))


all_class=[p.get("Pclass") for p in data]

class_count={c:all_class.count(c) for c in all_class}

#print(class_count)


all_age=[int(p.get("Age")) for p in data if p.get("Age").isdigit()]

youngest=min(all_age)

oldest=max(all_age)

# print("youngest age=",youngest)

# print("oldest age=",oldest)

youngest_passenger=[(p.get("Name"),p.get("Age")) for p in data if p.get("Age").isdigit() and int(p.get("Age"))==youngest]

#print(youngest_passenger)

oldest_passenger=[(p.get("Name"),p.get("Age")) for p in data if p.get("Age").isdigit() and int(p.get("Age"))==oldest]

#print(oldest_passenger)


first_ten=data[:11]

first_ten_names=[p.get("Name") for p in first_ten]

#print(first_ten_names)


boarding_stations=[p.get("Embarked") for p in data if len(p.get("Embarked"))>0]

bc={s:boarding_stations.count(s) for s in boarding_stations}

#print(bc)


# children_below_ten=[p.get("Age") for p in data if p.get("Age").isdigit() and int(p.get("Age"))<10]

# print(children_below_ten)

children_below_ten=[p for p in data if p.get("Age").isdigit() and int(p.get("Age"))<10]

#print(children_below_ten)

#print("children below ten count=",len(children_below_ten))

survived_children=[p for p in children_below_ten if p.get("Survived")=="1"]

#print("survived children count=",len(survived_children))


survived_count=survived_unsurvived.count("1")

survival_rate=(survived_count/passenger_count)*100

#print(survival_rate)


male_passengers=[p for p in data if p.get("Sex")=="male"]

male_survived=[p for p in male_passengers if p.get("Survived")=="1"]

male_survival_rate=(len(male_survived)/len(male_passengers))*100

#print("survival rate of male passengers=",male_survival_rate)


female_passengers=[p for p in data if p.get("Sex")=="female"]

female_survived=[p for p in female_passengers if p.get("Survived")=="1"]

female_survival_rate=(len(female_survived)/len(female_passengers))*100

#print("survival rate of female passengers=",female_survival_rate)


all_class=[p.get("Pclass") for p in data]

cl_count={cl:all_class.count(cl) for cl in all_class}

print(cl_count)

survived_cl=[p.get("Pclass") for p in data if p.get("Survived")=="1"]

cl_sur={cl:survived_cl.count(cl) for cl in survived_cl}

print(cl_sur)

for k,v in cl_count.items():

    s_c=cl_sur.get(k)

    rate=(s_c/v)*100

    print(k,rate)

