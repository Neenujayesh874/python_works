class IsFibonacciNumber:

    def solution(self,number):

        is_fibo_number=False

        p=0

        c=1

        n=p+c

        while n<=number:

            n=p+c

            p=c

            c=n

            if n==number:

                is_fibo_number=True

                break

        return is_fibo_number

        # is_fibo_number=True

        # p=0

        # c=1

        # fibo=[]

        # fibo.append(p)

        # fibo.append(c)

        # n=p+c

        # while n<=number:

        #     fibo.append(n)

        #     p=c

        #     c=n

        #     n=p+c

        # if number not in fibo:

        #     is_fibo_number=False

        # return(is_fibo_number)


fibo_instance=IsFibonacciNumber()

print(fibo_instance.solution(19))