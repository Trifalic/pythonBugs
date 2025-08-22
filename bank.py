class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        if amount < 0:
            print("Deposit amount must be positive")
        else:
            self.balance += amount
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
    
    def __str__(self):
        return f"Owner: {self.owner}, Balance: {self.balance}"


# Test code
acc1 = BankAccount("Tanishq", 1000)
acc1.deposit(500)
acc1.withdraw(200)
print(acc1)   # Expected output -> Owner: Tanishq, Balance: 1300
