file_path="file_operations\\cart\\cart_items_100.csv"

fr=open(file_path,"r")

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]

order_summary={}

for o in data:

    title=o.get("title")

    qty=int(o.get("quantity",0))

    if title in order_summary:

        order_summary[title]+=qty

    else:

        order_summary[title]=qty

print(order_summary)

max_order=max(order_summary.values())

min_order=min(order_summary.values())

most_ordered_item=[k for k,v in order_summary.items() if v==max_order]

print("most ordered",most_ordered_item)

least_ordered_item=[k for k,v in order_summary.items() if v==min_order]

print("least ordered",least_ordered_item)


user_summary={}

for o in data:

    user=o.get("user")

    if user in user_summary:

        user_summary[user]+=1

    else:

        user_summary[user]=1

#print(user_summary)

max_user=max(user_summary.values())

min_user=min(user_summary.values())

most_ordered_user=[k for k,v in user_summary.items() if v==max_user]

print("most ordered user",most_ordered_user)

least_ordered_user=[k for k,v in user_summary.items() if v==min_user]

print("most ordered user",least_ordered_user)