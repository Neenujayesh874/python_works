from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="tripwise_db"
)

cursor=connection.cursor()

query="""
insert into user(name,email,password) values(%s,%s,%s)
"""

# data=("anu","anu@gmail.com","anu123")

# cursor.execute(query,data)

data=[
    ("aravind","aravind@gmail.com","ar123"),
    ("rahul","rahul@gmail.com","rahul345"),
    ("aswin","aswin@gmail.com","ashwin765"),
    ("ramya","ramya@gmail.com","ramya23"),
]

cursor.executemany(query,data)

connection.commit()

print("query executed")

cursor.close()

connection.close()