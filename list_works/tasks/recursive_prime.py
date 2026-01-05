numbers=[2,4,5,10,13,14,13,11,7,9,7]

prime_lst=[]

for num in numbers:

    is_prime=True

    for i in range(2,num):

        if num%i==0:

            is_prime=False

            break
        
    if is_prime:

        prime_lst.append(num)

prime_set=set()
    
for n in prime_lst:

    if prime_lst.count(n)>1:

        prime_set.add(n)

print(prime_set)