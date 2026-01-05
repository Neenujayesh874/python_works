from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="tripwise_db"
)

cursor=connection.cursor()

query="update user set name=%s,password=%s where id=%s"

data=("rahulkumar","rahulk@123",4)

cursor.execute(query,data)

connection.commit()

print("query executed")

connection.close()

cursor.close()