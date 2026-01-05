lst=["10","20","hello","300","hai","4 00"]

numbers=[]

for el in lst:

    try:
        
        num=int(el)

        numbers.append(num)

    except Exception as e:

        continue

print(numbers)

print("max num=",max(numbers))

print("min num=",min(numbers))

print("total=",sum(numbers))

srt_numbers=sorted(numbers)

print("sorted list=",srt_numbers)