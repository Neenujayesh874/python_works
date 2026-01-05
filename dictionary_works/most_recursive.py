word="helloworld"

wc={}

for ch in word:

    if ch in wc:

        wc[ch]+=1

    else:

        wc[ch]=1

largest=0

for k in wc:

    if wc[k]>largest:

        largest=wc[k]

for k,v in wc.items():

    if v==largest:

        print(k)