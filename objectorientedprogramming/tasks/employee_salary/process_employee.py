import csv 

class Employee:

    def __init__(self):
        
        file_path="objectorientedprogramming\\tasks\\employee_salary\\employee_salary_dataset.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def employee_count(self):

        print(len(self.data))

    def unique_departments(self):

        unique_depts={e.get("Department") for e in self.data}

        print(unique_depts)

    def dept_emp_count(self):

        depts=[e.get("Department") for e in self.data]

        dept_e_count={d:depts.count(d) for d in depts}

        print(dept_e_count)

    def highest_exp(self):

        exp=[int(e.get("Experience_Years")) for e in self.data]

        max_exp=max(exp)

        highest_exp_emp=[{e.get("Name"):e.get("Experience_Years")} for e in self.data if int(e.get("Experience_Years"))==max_exp]

        print(highest_exp_emp)

    def emp_phd(self):

        phd_e=[e.get("Name") for e in self.data if e.get("Education_Level")=="PhD"]

        print(phd_e)

    def youngest_emp(self):

        ages=[int(e.get("Age")) for e in self.data]

        min_age=min(ages)

        youngest_e=[{e.get("Name"):e.get("Age")} for e in self.data if int(e.get("Age"))==min_age]

        print(youngest_e)

    def female_male_count(self):

        genders=[e.get("Gender") for e in self.data]

        gender_count={g:genders.count(g) for g in genders}

        print(gender_count)

    def emp_city_hyderabad(self):

        emp_city_hyd=[e.get("Name") for e in self.data if e.get("City")=="Hyderabad"]

        print(emp_city_hyd)

    def high_salary_emp(self):

        e_high_salary=[e.get("Name") for e in self.data if int(e.get("Monthly_Salary"))>=100000]

        print(e_high_salary)

    def sort_by_salary_emp(self):

        srt_salary=sorted(self.data,key=lambda e:int(e.get("Monthly_Salary")),reverse=True)

        srt_salary_emp=[{e.get("Name"):e.get("Monthly_Salary")} for e in srt_salary]

        print(srt_salary_emp)


employee_instance=Employee()

employee_instance.employee_count()

employee_instance.unique_departments()

employee_instance.dept_emp_count()

employee_instance.highest_exp()

employee_instance.emp_phd()

employee_instance.youngest_emp()

employee_instance.female_male_count()

employee_instance.emp_city_hyderabad()

employee_instance.high_salary_emp()

employee_instance.sort_by_salary_emp()