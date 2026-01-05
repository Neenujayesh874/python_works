def count_of_digits(number):

    if number==0:

        return 0
    
    return 1+count_of_digits(number//10)

print(count_of_digits(12345))