file_path="C:\\Users\\neenu\\OneDrive\\Desktop\\Development-journey\\Python-works\\file_operations\\tasks\\nums.txt"

fr=open(file_path,"r")

perfect_numbers=[]

for line in fr:

    num=int(line.rstrip("/n"))

    sum=0

    for i in range(1,num):

        if num%i==0:

            sum+=i

    if sum==num:

        perfect_numbers.append(num)

print(perfect_numbers)

