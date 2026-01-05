student_marks={
    "akash":54,
    "rahul":76,
    "arjun":30,
    "ammu":45,
    "aparna":86,
    "sneha":63
}

srt_marks=sorted(student_marks,key=lambda k:student_marks.get(k))

print(srt_marks)

srt_marks=sorted(student_marks,key=lambda k:student_marks.get(k),reverse=True)

print(srt_marks)
