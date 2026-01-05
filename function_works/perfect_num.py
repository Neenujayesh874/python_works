def is_perfect_num(num) :

    sum=0

    for i in range(1,num) :

        if num%i==0 :

            sum+=i

    return sum==num
    
print(is_perfect_num(6))

print(is_perfect_num(19))

print(is_perfect_num(28))