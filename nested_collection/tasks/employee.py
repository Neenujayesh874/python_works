employees = {
"E01": {"name": "Arjun", "dept": "HR"},
"E02": {"name": "Sara", "dept": "IT"},
"E03": {"name": "Manoj", "dept": "Finance"}
}

for e in employees:

    if employees[e]["name"]=="Sara":

        print(employees[e]["dept"])


for e in employees:

    if employees[e]["name"]=="Arjun":

        employees[e]["dept"]="Admin"

print(employees)


employees["E04"]={"name": "Lakshmi", "dept": "Marketing"}

print(employees)


for e in employees:

    print(e,employees[e]["name"])


print("number of employees=",len(employees))
