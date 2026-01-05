file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\numbers.txt"

fr=open(file_path,"r")

reversed_num=[]

for line in fr:

    num=int(line.rstrip("\n"))

    rev=0

    while num!=0:

        last_digit=num%10

        rev=rev*10+last_digit

        num=num//10

    reversed_num.append(rev)

print(reversed_num)
