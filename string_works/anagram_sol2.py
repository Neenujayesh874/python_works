def is_anagram(word1,word2):

    is_anagram_words=True

    if len(word1)!=len(word2):

        is_anagram_words=False

    for ch in word1:

        if word1.count(ch)!=word2.count(ch):

            is_anagram_words=False

            break

    return is_anagram_words

print(is_anagram("listen","silent"))

print(is_anagram("cats","sat"))
