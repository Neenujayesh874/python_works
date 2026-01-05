words = ["apple","dog","cat","pen"]

words_with_a=[]

for wrd in words:

    for i in range(0,len(wrd)):

        if wrd[i]=="a":

            words_with_a.append(wrd)

print(words_with_a)

