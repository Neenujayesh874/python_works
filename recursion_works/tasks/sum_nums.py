def sum_numbers(N):

    if N==1:

        return 1
    
    return N+sum_numbers(N-1)

print(sum_numbers(5))