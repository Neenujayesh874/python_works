from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="tripwise_db"
)

cursor=connection.cursor()

query="delete from user where id=%s"

data=(5,)

cursor.execute(query,data)

connection.commit()

print("query executed")

connection.close()

cursor.close()