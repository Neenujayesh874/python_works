# for r in range(1,6) :

#     for c in range(5,r,-1) :

#         print(" ",end="")

#     for c in range(1,r+1) :

#         print("* ",end="")

#     print()

for r in range(1,6) :

    for c in range(1,6-r) :

        print(" ",end="")

    for c in range(1,r+1) :

        print("* ",end="")

    print()

    