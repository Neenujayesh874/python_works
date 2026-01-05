class Bank:

    acc_num:int

    name:str

    acc_type:str

    balance:int

    def create_account(self,acc_num,name,acc_type,balance):

        self.acc_num=acc_num

        self.name=name

        self.acc_type=acc_type

        self.balance=balance

    def deposit(self,amount):

        self.balance+=amount

        print(f"your account {self.acc_num} credited with {amount} your available balance is {self.balance}")

    def withdraw(self,amount):

        if amount<=self.balance:
            
            self.balance-=amount

            print(f"your account {self.acc_num} debited with {amount} your available balance is {self.balance}")

        else:

            print("transaction failed insufficient balance")

    def balance_enquiry(self):
        
        print(f"hai {self.name} your acc bal is {self.balance}")


acc_instance1=Bank()

acc_instance1.create_account(123,"neenu","savings",1000)

acc_instance1.deposit(4000)

acc_instance1.withdraw(2000)

acc_instance1.balance_enquiry()