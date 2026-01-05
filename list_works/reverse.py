numbers=[10,20,30,40,50]

for i in range(0,len(numbers)//2):

    temp=numbers[i]

    numbers[i]=numbers[len(numbers)-i-1]

    numbers[len(numbers)-i-1]=temp

print(numbers)
