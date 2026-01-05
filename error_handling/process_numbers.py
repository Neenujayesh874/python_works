file_path="error_handling\\numbers.txt"

try:

    fr=open(file_path,"r")

    lst=[]

    for line in fr:

        line=line.rstrip("\n")

        try:

            num=int(line)

            lst.append(num)

        except Exception as e:

            continue

    print(lst)

    print("max num=",max(lst))

    print("min num=",min(lst))

    print("total=",sum(lst))

    num_count={num:lst.count(num) for num in lst}

    #print(num_count)

    max_count=max(num_count.values())

    most_freq=[k for k,v in num_count.items() if v==max_count]

    print(most_freq)

except Exception as e:

    print(e)