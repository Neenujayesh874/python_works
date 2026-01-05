file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\tasks\\name.txt"

fr=open(file_path,"r")

for line in fr:

    line=line.rstrip("\n")

    print(line[0],line[-1])
    