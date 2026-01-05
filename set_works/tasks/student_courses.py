python_students = {"Alice","Bob","Charlie"}

ml_students = {"Bob","David","Eve"}

students_both_pyandml=python_students.intersection(ml_students)

print(students_both_pyandml)

students_only_py=python_students.difference(ml_students)

print(students_only_py)

students_either_pyorml_or_both=python_students.union(ml_students)

print(students_either_pyorml_or_both)
