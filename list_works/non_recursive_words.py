words = ["hello","hai","hello","is"]

non_recursive_words=[]

for wrd in words:

    if words.count(wrd)==1:

        non_recursive_words.append(wrd)

print(non_recursive_words)



