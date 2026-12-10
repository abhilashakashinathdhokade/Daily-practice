# Q1. Simple ATM Withdrawal
# Create a class ATM with balance and amount. 
# Use a thread to withdraw money and raise a ValueError if the withdrawal amount is greater than the balance.


from threading import Thread

class ATM:
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount

    def withdraw(self):
        self.balance -= self.amount
        print("Withdrawal successful! Remaining Balance:", self.balance)

try:
    bal = int(input("Enter Balance: "))
    amt = int(input("Enter Amount to Withdraw: "))

    if amt <= 0 or amt > bal:
        raise ValueError("Invalid withdrawal amount")

    atm = ATM(bal, amt)
    t = Thread(target=atm.withdraw)
    t.start()
    t.join()

except ValueError as e:
    print("Error:", e)