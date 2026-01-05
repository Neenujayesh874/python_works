text="Python programming is very interesting"

text_words=text.split()

output=[wrd for wrd in text_words if len(wrd)>5]

print(output)
