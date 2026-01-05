limit=int(input("enter limit: "))

count_odd=0

count_even=0

for i in range(1,limit+1) :

    if i%2==0 :

        count_even+=1

    else :

        count_odd+=1

print("count of even nums: ",count_even)

print("count of odd nums: ",count_odd)