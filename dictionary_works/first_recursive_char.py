# word="balloon"

# wc={}

# for ch in word:

#     if ch not in wc:

#         wc[ch]=1
    
#     else:

#         print(ch)

#         break


def first_recursive_character(word):

    wc={}

    for ch in word:

        if ch in wc:

            return(ch)
        
        else:

            wc[ch]=1

    return None

print(first_recursive_character("hello"))
