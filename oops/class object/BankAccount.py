# Balance, initialize them using a constructor, create objects for two customers, and add a check_balance method.

# 1. Approach

# 1. Define the class and constructor (__init__): Set up BankAccount to store account_holder, acc_no, and balance whenever a new object is created.
# 2. Create the check_balance method: Print the account holder's name and current balance.
# 3. Instantiate objects: Create two separate customer objects and call check_balance() 


class BankAccount :
    def __init__(self,AccHolder,AccNo,Balance):
        self.AccHolder = AccHolder
        self.AccNo = AccNo
        self.Balance = Balance
    def display(self):
        print("Account holder:",self.AccHolder)
        print("Account number:",self.AccNo)
        print("Account balance:",self.Balance)
    def CheckBalance(self):
        print(f"Current Balance for {self.AccHolder}: {self.Balance}")
        

cust_1 = BankAccount("kavinila" , 101 , 2000)
cust_2 = BankAccount("madhu" , 102 , 3000)

cust_1.display()
cust_2.display()

#check balance 

cust_1.CheckBalance()
