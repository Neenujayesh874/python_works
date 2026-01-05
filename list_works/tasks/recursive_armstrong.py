numbers=[150,151,153,148,153,16341,1700,16341,153]

armstrong_set=set()

for num in numbers:

    digit_count=0

    temp1=num

    temp2=num
    
    while(temp1>0):

        temp1//=10

        digit_count+=1

    sum=0
    
    while(temp2>0):

        last_digit=temp2%10

        sum=sum+last_digit**digit_count

        temp2//=10

    if sum==num and numbers.count(num)>1:

        armstrong_set.add(num)

print(armstrong_set)
