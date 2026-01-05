from mysql import connector

class ExpenseTracker:

    def __init__(self):

        try:
        
            self.connection=connector.connect(
                host="localhost",
                user="root",
                password="Password@123",
                database="expensetracker_db"
            )

            self.cursor=self.connection.cursor()

            print("db connection ok")

        except Exception as e:

            print(e)

    def add_expense(self,**kwargs):

        try:
            
            columns=""

            values=""

            for k,v in kwargs.items():

                columns+=k+","

                values+="%s"+","

            columns=columns.rstrip(",")

            values=values.rstrip(",")

            query=f"insert into expense ({columns}) values ({values})"

            data=[v for k,v in kwargs.items()]

            self.cursor.execute(query,data)

            self.connection.commit()

            print("record inserted")

        except Exception as e:

            print(e)

    def list_expense(self):

        try:

            query=f"select * from expense"

            self.cursor.execute(query)

            records=self.cursor.fetchall()

            for row in records:

                print(row)

        except Exception as e:

            print(e)

    def retrieve_expense(self,id=None):

        try:

            query=f"select * from expense where id=%s"

            data=(id,)

            self.cursor.execute(query,data)

            record=self.cursor.fetchone()

            print(record)

        except Exception as e:

            print(e)

    def delete_expense(self,id=None):

        try:

            query=f"delete from expense where id=%s"

            data=(id,)

            self.cursor.execute(query,data)

            self.connection.commit()

            print("record deleted")

        except Exception as e:

            print(e)

    def update_expense(self,id,**kwargs):

        try:

            placeholder=""

            for k,v in kwargs.items():

                placeholder+=k+"="+"%s"+","

            placeholder=placeholder.rstrip(",")

            query=f"update expense set {placeholder} where id={id}"

            data=[v for k,v in kwargs.items()]

            self.cursor.execute(query,data)

            self.connection.commit()

            print("record updated")

        except Exception as e:

            print(e)


expense_tracker_instance=ExpenseTracker()

# expense_tracker_instance.add_expense(name='akhil',email='akhil@gmail.com',password='akhil@123',expense_title='bus ticket',amount=60,category='travel',priority='need',payment_method='cash')

# expense_tracker_instance.add_expense(name='arya',email='arya@gmail.com',password='arya@123',expense_title='petrol',amount=200,category='fuel',priority='need',payment_method='upi')

# expense_tracker_instance.add_expense(name='arjun',email='arjun@gmail.com',password='arjun@246',expense_title='online shopping',amount=2000,category='other',priority='need',payment_method='upi')

# expense_tracker_instance.add_expense(name='sneha',email='sneha@gmail.com',password='sneharajeev',expense_title='electricity bill',amount=1800,category='bills',priority='need',payment_method='upi')

# expense_tracker_instance.list_expense()

# expense_tracker_instance.retrieve_expense(id=2)

# expense_tracker_instance.delete_expense(id=4)

# expense_tracker_instance.update_expense(id=1,password="akhil356",amount=80)