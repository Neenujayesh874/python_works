file_path="error_handling\\nums.txt"

fr=open(file_path,"r")

all_nums=[]

for line in fr:

    line=line.rstrip("\n")
    
    try:

        num=int(line)

        all_nums.append(num)

    except Exception as e:

        continue

print(all_nums)

even_nums=[num for num in all_nums if num%2==0]

print(even_nums)

even_nums_count={num:even_nums.count(num) for num in even_nums}

print(even_nums_count)

max_count=max(even_nums_count.values())

most_freq=[k for k,v in even_nums_count.items() if v==max_count]

print(most_freq)
