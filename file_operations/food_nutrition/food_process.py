file_path="file_operations\\food_nutrition\\Food_Nutrition_Dataset.csv.xls"

fr=open(file_path,"r")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]


print("number of food items=",len(data))

print()


all_categories=[fd.get("category") for fd in data]

print("all categories=",all_categories)

print()


food_categories={c:all_categories.count(c) for c in all_categories}

print("food and categories",food_categories)

print()


max_count=max(food_categories.values())

#print(max_count)

max_category=[k for k,v in food_categories.items() if v==max_count]

print("category with highest food counts=",max_category)

print()


iron_val={fd.get("food_name"):fd.get("iron") for fd in data}

max_iron=max(iron_val.values())

iron_rich_food=[k for k,v in iron_val.items() if v==max_iron]

print("iron rich food=",iron_rich_food)

print()

min_iron=min(iron_val.values())

iron_def_food=[k for k,v in iron_val.items() if v==min_iron]

print("iron deficient food=",iron_def_food)

print()


all_carbs=[float(fd.get("carbs")) for fd in data]

carbs_avg=sum(all_carbs)/len(all_carbs)

print("average carbs=",carbs_avg)

print()


srt_protein=sorted(data,key=lambda fd:fd.get("protein"),reverse=True)

print("sorted by protein-decscending",srt_protein)

print()

top_five=srt_protein[:5]

print("top 5 data=",top_five)

print()

top_five_foods=[f.get("food_name") for f in top_five]

print("top 5 foods=",top_five_foods)

print()


cat_cal={}

for fd in data:

    cat=fd.get("category")

    cal=float(fd.get("calories"))

    if cat in cat_cal:

        cat_cal[cat]+=cal

    else:

        cat_cal[cat]=cal

#print(cat_cal)

max_cal=max(cat_cal.values())

max_cal_cat=[k for k,v in cat_cal.items() if v==max_cal]

print("categories with highest calorie contribution=",max_cal_cat)

print()