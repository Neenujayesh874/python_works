arr=[1,5,7,9,12,15,16,19,20]

count_even=0

count_odd=0

print("even numbers:")

for num in arr:

    if num%2==0:

        print(num,end=" ")

        count_even+=1

print()

print("odd numbers:")

for num in arr:

    if num%2!=0:

        print(num,end=" ")

        count_odd+=1

print()

print("count of even numbers=",count_even)

print("count of odd numbers=",count_odd)



    