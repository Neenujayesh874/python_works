num1=int(input('enter num1: '))

num2=int(input('enter num2: '))

try:

    result=num1/num2

    print(result)

except Exception as e:

    num2=int(input('enter num2: '))

    result=num1/num2

    print(result)

finally:

    print("sending text message..........")

    print("sending email............")