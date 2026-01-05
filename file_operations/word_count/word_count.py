file_path="file_operations\\word_count\\story.txt"

fr=open(file_path,"r")

for line in fr:

    words=line.split(" ")

wc={}

for w in words:

    w=w.rstrip(",")

    w=w.rstrip(".")

    if w in wc:

        wc[w]+=1

    else:

        wc[w]=1

print(wc)

max_count=max(wc.values())

for k,v in wc.items():

    if v==max_count and k.isalpha():

        print(k,v)