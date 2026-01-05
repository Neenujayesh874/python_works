file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\numbers.txt"

fr=open(file_path,"r")

reversed_num=[]

for line in fr:

    num=line.rstrip("\n")

    rev=num[::-1]

    reversed_num.append(int(rev))

print(reversed_num)