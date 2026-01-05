age=int(input("enter age "))

if age>=18 :

    test_pass=input("is test passed(yes/no) ")

    if test_pass=="yes" :

        print("license approved")

    elif test_pass=="no" :

        print("test not cleared")

    else :

        print("invalid")

else :

    print("not eligibe due to age")