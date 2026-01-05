# def display_hello_world(limit):

#     if limit==0:

#         return
    
#     print("hello world")

#     return display_hello_world(limit-1)

# display_hello_world(5)


def display_numbers(limit):

    if limit==0:

        return
    
    print(limit)

    return display_numbers(limit-1)

display_numbers(15)