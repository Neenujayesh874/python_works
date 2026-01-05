treasure={
    "box1":"gold",
    "box2":"silver",
    "box3":"diamond",
    "box4":"platinum"
}

print(treasure["box3"])

treasure["box5"]="iron"

print(treasure)

if "box6" not in treasure:

    treasure["box6"]="copper"

print(treasure)

for k in treasure:

    print(k,treasure[k])

for k in treasure:

    print(k)


# all_keys=treasure.keys()

# for k in all_keys:
    
#     print(k)

for k in treasure.keys():

    print("key:",k)

for v in treasure.values():

    print("value:",v)

for k,v in treasure.items():

    print(k,v)


print(treasure.get("box2"))

print(treasure.get("box10"))

print(treasure.get("box7","empty box"))


treasure.pop("box3")

print(treasure)