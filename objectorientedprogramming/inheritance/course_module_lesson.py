class Course:

    def __init__(self,course_name):

        self.course_name=course_name

    def display(self):
        
        print(f"course name:{self.course_name}")

class Module(Course):

    def  __init__(self,course_name,module_name):

        super().__init__(course_name)

        self.module_name=module_name

    def display(self):

        super().display()

        print(f"module name:{self.module_name}")

class Lesson(Module):

    def __init__(self,course_name,module_name,lesson_name):

        super().__init__(course_name, module_name)

        self.lesson_name=lesson_name

    def display(self):
        
        super().display()

        print(f"lesson name:{self.lesson_name}")

lesson_instance=Lesson("python django","oops","inheritance")

lesson_instance.display()