from mysql import connector

connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="courses_db"
)

cursor=connection.cursor()

query="insert into courses (course_name,duration_months,fees,department) values (%s,%s,%s,%s)"

data=[
    ('python programming',6,65000, 'IT'),
    ('digital electronics',4,45000, 'Electronics'),
    ('embedded systems',6,67000, 'Electronics'),
    ('data science',8,75000,'IT')
]

cursor.executemany(query,data)

connection.commit()

print("record inserted")

cursor.close()

connection.close()