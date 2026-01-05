for r in range(1,5):

    for c in range(1,5):

        if r+c==2 or r+c==6:

            print("A",end=" ")

        if r+c==3 or r+c==7:

            print("B",end=" ")

        if r+c==4 or r+c==8:

            print("C",end=" ")

        if r+c==5:

            print("D",end=" ")

    print()


# letters="ABCD"

# for r in range(4):

#     index=r

#     for c in range(4):

#         print(letters[index],end=" ")

#         index+=1

#         if index==4:

#             index=0

#     print()

# for r in range(4):

#     for c in range(4):

#         if r+c<=3:

#             print(letters[r+c],end=" ")

#         else:

#             print(letters[r+c-4],end=" ")

#     print()