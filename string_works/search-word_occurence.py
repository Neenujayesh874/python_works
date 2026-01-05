words="abcdcdbaaabcd"

search_word="aa"

count=0

for i in range(0,11):

    if words[i:i+2]==search_word:

        count+=1

print(count)

    
    
