# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1. Create a class named Order with:
# o Order ID
# o Product Name
# o Quantity
# o Available Stock
# 2. Create the following methods:
# o place_order()
# o update_stock()
# o display_order()
# 3. Handle the following exceptions:
# o Invalid Order ID
# o Quantity less than or equal to zero
# o Ordered quantity greater than available stock
# 4. Create two threads:
# o Order Processing Thread
# o Stock Update Thread
# 5. Display the updated stock after order processing

from threading import Thread, Event

class Order:
    def __init__(self, oid, product, qty, stock):
        self.oid = oid
        self.product = product
        self.qty = qty
        self.stock = stock
        self.order_done = Event()

    def place_order(self):
        print("\nOrder Processing Thread")
        print("Order placed successfully!")
        self.order_done.set()

    def update_stock(self):
        self.order_done.wait()

        print("\nStock Update Thread")
        self.stock = self.stock - self.qty
        print("Stock updated successfully!")

    def display_order(self):
        print("\nOrder Details")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Quantity:", self.qty)
        print("Available Stock:", self.stock)


try:
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID")

    product = input("Enter Product Name: ")

    qty = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero")

    if qty > stock:
        raise ValueError("Ordered quantity is greater than available stock")

    o = Order(oid, product, qty, stock)

    t1 = Thread(target=o.place_order)
    t2 = Thread(target=o.update_stock)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    o.display_order()

except ValueError as e:
    print("Error:", e)