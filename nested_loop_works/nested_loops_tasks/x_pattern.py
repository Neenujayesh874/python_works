n=5

for r in range(1,n+1):

    for c in range(1,n+1):

        if r==c or r+c==n+1:

            print("1",end=" ")

        else:

            print("0",end=" ")

    print()
    