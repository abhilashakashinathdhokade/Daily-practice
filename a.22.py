# Q1. Bank Account Transaction System (Difficult – 8 Marks)
# Create a Python program for a bank transaction system:

# 1.Create a class named BankAccount with:
# Account Number
# Account Holder Name
# Current Balance
# Withdrawal Amount

# 2.Create the following methods:
# withdraw_amount()
# update_balance()
# display_details()

# 3.Handle the following exceptions:
# Invalid Account Number (must be numeric)
# Withdrawal amount less than or equal to zero
# Insufficient balance (withdrawal amount greater than current balance)

# 4.Create two threads:
# Withdrawal Processing Thread
# Balance Update Thread
# Display the updated balance after the transaction.




from threading import Thread, Event

class BankAccount:
    def __init__(self, acc_no, name, balance, amount):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.amount = amount
        self.withdraw_done = Event()

    def withdraw_amount(self):
        print("\nWithdrawal Processing Thread")
        print(f"Processing withdrawal of {self.amount}...")
        self.withdraw_done.set()

    def update_balance(self):
        self.withdraw_done.wait()
        print("\nBalance Update Thread")
        self.balance = self.balance - self.amount
        print("Account balance updated successfully!")

    def display_details(self):
        print("\nAccount Summary")
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.name)
        print("Withdrawn Amount:", self.amount)
        print("Remaining Balance:", self.balance)


try:
    acc_no = input("Enter Account Number: ")
    if not acc_no.isdigit():
        raise ValueError("Invalid Account Number")

    name = input("Enter Account Holder Name: ")
    balance = float(input("Enter Current Balance: "))
    amount = float(input("Enter Withdrawal Amount: "))

    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than zero")

    if amount > balance:
        raise ValueError("Insufficient balance for this withdrawal")

    acc = BankAccount(acc_no, name, balance, amount)

    t1 = Thread(target=acc.withdraw_amount)
    t2 = Thread(target=acc.update_balance)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    acc.display_details()

except ValueError as e:
    print("Error:", e)