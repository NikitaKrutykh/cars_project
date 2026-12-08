class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        self.history = [] #If you just write history = [], it will be a local variable, not an object attribute.
    def deposit(self, amount):
        if amount < 0 or amount == 0:
            print("Incorrect Amount")
            return False
        else:
            self.balance = self.balance + amount
            self.history.append(f"Deposit: +{amount}")
            return True
    def withdraw(self, amount):
        if amount > self.balance:
            print("Not Enough Money")
            return False 
        elif amount < 0 or amount == 0:
            print("Incorrect Amount")
            return False
        else:
            self.balance = self.balance - amount
            self.history.append(f"Withdraw: -{amount}")
            return True 
    def show_balance(self):
        print(self.owner, self.balance)
        return self.balance
    def transfer(self, account, amount):
            result = self.withdraw(amount) #Instead of directly modifying attributes, you can use the already created methods withdraw() and deposit().
            if result: #Instead of if result == True i should use result: because resault almost have logical value
                account.deposit(amount) #account is the recipient object, and self is the sender object.
                self.history.append(f"Transfer: -{amount} to: {account.owner}")
                return True
            else:
                print("Not correct amount")
                return False
            #here was else: print("Not enough money") but withdraw() prints himself this message
    def show_history(self):
        print(f"{self.owner}'s history: {self.history}")
test_account = BankAccount("Test", 1000)
test_balance = test_account.show_balance()
test_deposite = test_account.deposit(500)
test_withdraw = test_account.withdraw(100)
test_account.show_balance()
test_account.show_history()

account1 = BankAccount("Nikita", 1000)
account2 = BankAccount("Alex", 500)
account1.transfer(account2, 200)
account1.show_balance() #show_history() only prints the history but doesn't return anything. Therefore, the variables account1_history and account2_history get the value None. In this case, the variables are not needed.
account2.show_balance()
account1_history = account1.show_history()
account2_history = account2.show_history()