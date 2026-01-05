def fibonacci(N):

    if N==1:

        return 0
    
    elif N==2:

        return 1
    
    return fibonacci(N-1)+fibonacci(N-2)

print(fibonacci(8))
