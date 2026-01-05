# def display_numbers(N):

#     if N==0:

#         return
    
#     print(N)

#     return display_numbers(N-1)

# display_numbers(10)


def display_numbers(N):

    if N==0:

        return

    display_numbers(N-1)

    print(N)

display_numbers(10)