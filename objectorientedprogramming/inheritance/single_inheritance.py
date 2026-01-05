class Person:

    def __init__(self,name,age,gender):

        self.name=name

        self.age=age

        self.gender=gender

    def display(self):

        print(f"Name:{self.name} Age:{self.age} Gender:{self.gender}")

class Student(Person):

    def __init__(self,name,age,gender,rollno,course):

        super().__init__(name,age,gender)

        self.rollno=rollno

        self.course=course

    def display(self):
        
        super().display()

        print(f"Roll no.:{self.rollno} Course:{self.course}")    

student_instance1=Student("neenu",22,"female",123,"django")

student_instance1.display()