text="communication"

vowels="aeiou"

output={w for w in text.casefold() if w in vowels}

print(output)