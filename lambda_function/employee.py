employees=[
    ["sam",34000,4],
    ["ram",44000,3],
    ["jacob",54000,5],
    ["tahrun",74000,6],
    ["jibin",24000,1],
]

srt_emp_exp=sorted(employees,key=lambda lst:lst[2])

print(srt_emp_exp)

srt_emp_sal=sorted(employees,key=lambda lst:lst[1])

print(srt_emp_sal)
