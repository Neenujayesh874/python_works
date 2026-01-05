def reverse_num(number):

    if number==0:

        return ""

    return str(number%10)+str(reverse_num(number//10))

print(reverse_num(123))