def sum_of_n(limit):

    if limit==1:

        return 1

    return limit+sum_of_n(limit-1)

print(sum_of_n(5))


"""
sum_of_n(5)
5+sum_of_n(4)=>5+10=15
4+sum_of_n(3)=>4+6=10
3+sum_of_n(2)=>3+3=6
2+sum_of_n(1)=>2+1=3
sum_of_n(1)=>1

"""