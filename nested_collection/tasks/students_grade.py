students = {
"101":{"name":"Rahul","age": 14,"grade":"B"},
"102":{"name":"Anita","age": 15,"grade":"A"}
}

print(students["102"]["name"])


students["101"]["grade"]="A+"

print(students)


students["103"]={"name":"Vikram","age": 16,"grade":"B+"}

print(students)


for k,v in students.items():

    print(k,"->",v["name"])
