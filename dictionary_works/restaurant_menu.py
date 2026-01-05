menu_items={
    "tea":12,
    "coffee":15,
    "dosa":75,
    "biriyani":180,
    "friedrice":150
    }

for k in menu_items.keys():

    print(k)

for k,v in menu_items.items():

    print(k,v)

for k,v in menu_items.items():

    if v<50:

        print(k)


# item_price=menu_items.get("dosa",0)

# print(item_price)

item_price=menu_items.get("noodles",0)

print(item_price)


if "friedrice" in menu_items:

    menu_items["friedrice"]+=15

print(menu_items)