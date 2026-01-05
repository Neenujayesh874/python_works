# words=["cat","act","dam","mad","malayalam","madam"]

# palindrome_words=[]

# for wrd in words:

#     if wrd[::-1]==wrd:

#         palindrome_words.append(wrd)

# print(palindrome_words)

def palindrome_words(words):

    p_words=[]

    for wrd in words:

        if wrd==wrd[::-1]:

            p_words.append(wrd)

    return p_words

words=["cat","act","dam","mad","malayalam","madam"]

print(palindrome_words(words))