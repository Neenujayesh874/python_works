nums_ending_5=[]

for num in range(1,101):

    if num%5==0 and num%10!=0:

        nums_ending_5.append(num)

print(nums_ending_5)
