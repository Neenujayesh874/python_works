n=5

for r in range(1,n+1):

    for c in range(1,n+1):

        if r==1 or c==1 or r==n or c==n:

            print("1",end=" ")

        else:

            print("0",end=" ")

    print()
    