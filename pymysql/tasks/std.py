from mysql import connector

class Students:

        def __init__(self):

            try:
            
                self.connection=connector.connect(
                    host="localhost",
                    user="root",
                    password="Password@123",
                    database="stds_db"
                )

                self.cursor=self.connection.cursor()

                print("db connection ok")

            except Exception as e:

                print(e)

        def add_student(self,**kwargs):
            
            try:
            
                columns=""

                values=""

                for k,v in kwargs.items():
                    
                    columns+=k+","

                    values+="%s"+","

                columns=columns.rstrip(",")

                values=values.rstrip(",")

                query=f"insert into students ({columns}) values ({values})"

                data=[v for k,v in kwargs.items()]

                self.cursor.execute(query,data)

                self.connection.commit()

                print("record inserted")

            except Exception as e:

                print(e)

        def list_students(self):
             
            try:

                query="select * from students"

                self.cursor.execute(query)

                records=self.cursor.fetchall()

                for row in records:

                    print(row)

            except Exception as e:

                print(e)

        def retrieve_student(self,id=None):

            try:

                query="select * from students where student_id=%s"

                data=(id,)

                self.cursor.execute(query,data)

                record=self.cursor.fetchone()

                print(record)

            except Exception as e:

                print(e)

        def delete_student(self,id=None):

            try:

                query="delete from students where student_id=%s"

                data=(id,)

                self.cursor.execute(query,data)

                self.connection.commit()

                print("record deleted")

            except Exception as e:

                print(e)

        def update_student(self,id,**kwargs):

            try:

                placeholder=""

                for k,v in kwargs.items():

                    placeholder+=k+"="+"%s"+","

                placeholder=placeholder.rstrip(",")

                query=f"update students set {placeholder} where student_id={id}"

                data=[v for k,v in kwargs.items()]

                self.cursor.execute(query,data)

                self.connection.commit()

                print("record updated")

            except Exception as e:

                print(e)




student_instance=Students()

#student_instance.add_student(name="Anu",email="anu@gmail.com",age=21,department="CS")

#student_instance.add_student(name="Parthiv",email="parthiv@gmail.com",age=22,department="ECE")

#student_instance.add_student(name="Ramya",email="ramya@gmail.com",age=22,department="ECE")

#student_instance.list_students()

# student_instance.retrieve_student(id=3)

# student_instance.delete_student(id=1)

# student_instance.update_student(id=2,age=21,department="CS")