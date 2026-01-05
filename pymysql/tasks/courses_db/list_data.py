from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="courses_db"
)

cursor=connection.cursor()

query="select * from courses"

cursor.execute(query)

records=cursor.fetchall()

for row in records:

    print(row)

cursor.close()

connection.close()