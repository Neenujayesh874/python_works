word1="silent"

word2="sent"

# is_container=True

# for ch in word2:

#     if ch not in word1:

#         is_container=False

#         break

# print(is_container)

word1_set=set(word1)

word2_set=set(word2)

print(word1_set.issuperset(word2_set))
