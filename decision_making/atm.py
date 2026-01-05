db_pin=1234

db_balance=5000

pin=int(input("enter pin "))

if db_pin==pin :

    amount=int(input("enter amount "))

    if amount<=db_balance :

        print("transaction successful")

    else :

        print("insufficient balance")

else :

    print("incorrect pin")