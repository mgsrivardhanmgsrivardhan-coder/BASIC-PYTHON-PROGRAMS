class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        self.balance = self.balance - amount
        print("Withdrawn:", amount)

    def show_details(self):
        print("Account No:", self.acc_no)
        print("Name:", self.name)
        print("Balance:", self.balance)

# Create account
acc1 = BankAccount(20242026, "vardhan", 5000)

# Use it
acc1.show_details()
acc1.deposit(1000)
acc1.withdraw(5000)
acc1.show_details()
