words=["hai","hello","hai","hello","python"]

word_count={}

for wrd in words:

    if wrd in word_count:

        word_count[wrd]+=1

    else:

        word_count[wrd]=1

print(word_count)
