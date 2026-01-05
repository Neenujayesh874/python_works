words = ["hello","hai","hello","is"]

recursive_words=[]

for wrd in words:

    if words.count(wrd)>1 and wrd not in recursive_words:

        recursive_words.append(wrd)

print(recursive_words)

# words.sort()

# recursive_words=[]

# for l in range(0,len(words)):

#     for r in range(l+1,len(words)):

#         if words[l]==words[r] and words[l] not in recursive_words:

#             recursive_words.append(words[l])

# print(recursive_words)



