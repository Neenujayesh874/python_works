file_path="file_operations\\py_basics_report\\python_basics_report.csv"

fr=open(file_path,"r")

# for line in fr:

#     print(line)

import csv

reader=csv.DictReader(fr)

data=[row for row in reader]

#fr.close()

#print(data)


# print("student count=",len(data))


all_names=[s.get("NAME") for s in data]

#print(all_names)


python_batch_students=[s.get("NAME") for s in data if s.get("BATCH")=="Python"]

#print(python_batch_students)


full_attendance_st=[s.get("NAME") for s in data if float(s.get("PRESENT_%"))==100]

#print(full_attendance_st)


st_mcq1_marks=[(s.get("NAME"),s.get("MCQ1")) for s in data]

#print(st_mcq1_marks)


all_overall=[s.get("OVERALL") for s in data]

highest_overall=max(all_overall)

top_performer=[s.get("NAME") for s in data if s.get("OVERALL")==highest_overall]

#print(top_performer)


low_performers=[s.get("NAME") for s in data if s.get("OVERALL")!="-" and float(s.get("OVERALL"))<30]

#print(low_performers)


all_batch=[s.get("BATCH") for s in data]

#print("Total Python students=",all_batch.count("Python"))

#print("Total Data Science students=",all_batch.count("Data Science"))


absent=[s.get("NAME") for s in data if float(s.get("ABSENT_%"))>20]

print(absent)


overall_srt=sorted(data,key=lambda s:float(s.get("OVERALL")) if s.get("OVERALL")!="-" else 0,reverse=True)

# print(overall_srt)

name_overall=[{s.get("NAME"):s.get("OVERALL")} for s in overall_srt]

# print(name_overall)


# fr=open(file_path,"r")

# file_path_py="file_operations\\py_basics_report\\py_batch_report.csv"

# file_path_ds="file_operations\\py_basics_report\\ds_batch_report.csv"

# fw_py=open(file_path_py,"w")

# fw_ds=open(file_path_ds,"w")

# for line in fr:

#     line=line.rstrip("\n")

#     batch=line.split(",")[13]

#     if batch=="Python":

#         fw_py.write(line+"\n")

#     elif batch=="Data Science":

#         fw_ds.write(line+"\n")