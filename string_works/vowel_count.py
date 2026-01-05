def vowel_count(word):

    count=0

    VOWELS="aeiou"

    for ch in word.casefold():

        if ch in VOWELS:

            count+=1

    return count

print(vowel_count("hello"))

print(vowel_count("python programming"))

print(vowel_count("GOOD MORNING"))
