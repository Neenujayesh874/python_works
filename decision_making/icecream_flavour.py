flavour=int(input("enter your flavour choice(1-4):"))

match flavour :

    case 1:

        print("chocolate")

    case 2:

        print("vanilla")

    case 3:

        print("strawberry")

    case 4:

        print("butterscotch")

    case _:

        print("invalid choice")