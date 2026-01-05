def is_anagram(word1,word2):

    srt_word1=sorted(word1)

    srt_word2=sorted(word2)

    return srt_word1==srt_word2

print(is_anagram("listen","silent"))

print(is_anagram("morning","evening"))

print(is_anagram("rescue","secure"))