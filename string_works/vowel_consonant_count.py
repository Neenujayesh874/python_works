def display_vowel_and_consonant_count(word):

    count_vowel=0

    count_consonant=0

    VOWELS="aeiou"

    for ch in word.casefold():

        if ch in VOWELS:

            count_vowel+=1

        elif ch not in VOWELS and ch.isalpha():

            count_consonant+=1

    print("vowel count=",count_vowel)

    print("consonant count=",count_consonant)

display_vowel_and_consonant_count("goodmorning")

