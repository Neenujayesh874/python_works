# superhero={"name":"minnal murali","universe":"basil universe","powers":"run,magnet"}

# print(superhero["name"])

# print(superhero["powers"])

employee={"id":123,"name":"ammu","department":"hr","location":"thrissur","salary":50000}

print(employee)

print(employee["name"])

employee["email"]="ammu@gmail.com"

print(employee)

employee["salary"]=65000

print(employee)

employee["phone"]=9876543210

print(employee)

if "location" in employee:

    print("exist")

else:

    print("not exist")