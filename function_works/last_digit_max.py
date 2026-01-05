def last_digit_max(num1,num2) :

    last_digit_num1=num1%10

    last_digit_num2=num2%10

    return num1 if last_digit_num1>last_digit_num2 else num2

print(last_digit_max(228,134))

print(last_digit_max(57,332))