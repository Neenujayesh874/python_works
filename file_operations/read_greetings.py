file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\greetings.txt"

fr=open(file_path,"r")

# for line in fr:

#     print(line)

st={line.rstrip("\n") for line in fr}

print(st)