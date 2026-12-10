# Q.Library Book Issue System (Difficult – 8 Marks)
# Create a Python program for a library management system:
# 1.Create a class named LibraryBook with:
#Book ID
#Book Title
#Copies to Issue
#Available Copies

#2.Create the following methods:
#issue_book()
#update_inventory()
#display_status()

#3.Handle the following exceptions:
#Invalid Book ID (must be numeric)
#Copies to issue less than or equal to zero
#Copies to issue greater than available copies

#4.Create two threads:
#Book Issue Thread
#Inventory Update Thread
#Display the updated copy count after issuing the book.


from threading import Thread, Event

class LibraryBook:
    def __init__(self, book_id, title, issue_qty, available_copies):
        self.book_id = book_id
        self.title = title
        self.issue_qty = issue_qty
        self.available_copies = available_copies
        self.issue_done = Event()

    def issue_book(self):
        print("\nBook Issue Thread")
        print(f"Issuing {self.issue_qty} copy/copies of '{self.title}'...")
        self.issue_done.set()

    def update_inventory(self):
        self.issue_done.wait()
        print("\nInventory Update Thread")
        self.available_copies = self.available_copies - self.issue_qty
        print("Library inventory updated successfully!")

    def display_status(self):
        print("\nBook Issue Summary")
        print("Book ID:", self.book_id)
        print("Book Title:", self.title)
        print("Copies Issued:", self.issue_qty)
        print("Remaining Copies:", self.available_copies)


try:
    book_id = input("Enter Book ID: ")
    if not book_id.isdigit():
        raise ValueError("Invalid Book ID")

    title = input("Enter Book Title: ")
    issue_qty = int(input("Enter Copies to Issue: "))
    available_copies = int(input("Enter Available Copies: "))

    if issue_qty <= 0:
        raise ValueError("Copies to issue must be greater than zero")

    if issue_qty > available_copies:
        raise ValueError("Not enough copies available in the library")

    lb = LibraryBook(book_id, title, issue_qty, available_copies)

    t1 = Thread(target=lb.issue_book)
    t2 = Thread(target=lb.update_inventory)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    lb.display_status()

except ValueError as e:
    print("Error:", e)