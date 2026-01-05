class Fibonacci:

    def solution(self,num):

        p=0

        c=1

        print(p,c,end=" ")

        for _ in range(num-2):

            n=p+c

            print(n,end=" ")

            p=c

            c=n

fib=Fibonacci()

fib.solution(10)