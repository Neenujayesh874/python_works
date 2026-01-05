def is_pangram(text):

    ALPHABETS="abcdefghijklmnopqrstuvwxyz"

    is_pangram=True

    for ch in ALPHABETS:

        if ch not in text.casefold():

            is_pangram=False

            break

    return is_pangram

print(is_pangram("the quick brown fox jumps over the lazy dog"))

print(is_pangram("hello world"))
      

