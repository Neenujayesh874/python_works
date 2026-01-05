file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\numbers.txt"

fr=open(file_path,"r")

odd_num=[]

even_num=[]

for line in fr:

    if int(line.rstrip("\n"))%2==0:

        even_num.append(int(line.rstrip("\n")))

    else:

        odd_num.append(int(line.rstrip("\n")))

print(odd_num)

print(even_num)

# for line in fr:

#     num=int(line.rstrip("\n"))

#     if num%2==0:

#         even_num.append(num)

#     else:

#         odd_num.append(num)

# print(odd_num)

# print(even_num)
