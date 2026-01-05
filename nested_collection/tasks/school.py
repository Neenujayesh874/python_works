school = {
"class10": {
"teacher": "Mr. Kumar",
"students": {"S1": "Ravi", "S2": "Meena"}
},
"class9": {
"teacher": "Mrs. Sharma",
"students": {"S1": "Amit", "S2": "Priya"}
}
}

# print(school["class9"]["teacher"])

for c in school:

    if c=="class9":

        print(school[c]["teacher"])
