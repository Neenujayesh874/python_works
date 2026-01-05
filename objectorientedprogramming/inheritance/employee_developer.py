class Employee:

    def __init__(self,id,dept,salary):

        self.id=id

        self.dept=dept

        self.salary=salary

    def display(self):
        
        print(f"id:{self.id} department:{self.dept} salary:{self.salary}")

class Developer(Employee):

    def __init__(self,id,dept,salary,lang,framework):

        super().__init__(id,dept,salary)

        self.lang=lang

        self.framework=framework

    def display(self):

        super().display()

        print(f"programming language:{self.lang} framework:{self.framework}")

developer_instance=Developer(123,"web developer",55000,"python","django")

developer_instance.display()