from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="courses_db"
)

cursor=connection.cursor()

query="update courses set duration_months=%s,fees=%s where id=%s"

data=(7,70000,3)

cursor.execute(query,data)

connection.commit()

print("record updated")

cursor.close()

connection.close()