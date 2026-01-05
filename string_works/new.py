text="racecar"

for i in range(0,len(text)-2):

    for j in range(i+3,len(text)+1):

        if text[i:j]==text[i:j][::-1]:

            print(text[i:j])
