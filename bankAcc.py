class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= amount

    def get_balance(self):
        return self.balance


acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)
print("Final Balance:", acc.get_balance())

# Final Balance: 1300 (Output)