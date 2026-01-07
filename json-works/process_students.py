from json import load

file_path="json-works\\students.json"

fr=open(file_path,"r",encoding="utf-8")

data=load(fr)

for st in data:

    print(st)