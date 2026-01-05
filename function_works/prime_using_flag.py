def is_prime(number):

    flag=True

    for i in range(2,number):

        if number%i==0:

            flag=False

            break

    return flag

print(is_prime(7))

print(is_prime(24))

print(is_prime(29))

