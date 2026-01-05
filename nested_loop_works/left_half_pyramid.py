for r in range(1,6) :

    for c in range(1,6-r) :

        print(" ",end="\t")
        
    for c in range(6-r,6):

        print("*",end="\t")

    print()

# for r in range(1,6) :

#     for c in range(1,6-r) :

#         print(" ",end="\t")
        
#     for c in range(1,r+1):

#         print("*",end="\t")

#     print()