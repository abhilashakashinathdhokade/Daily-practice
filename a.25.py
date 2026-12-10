# Q2.Student Marks Validator 
# Create a class Student with name and marks. 
# Raise a ValueError if marks are less than 0 or greater than 100, and display the result using a thread.


from threading import Thread

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show_result(self):
        status = "Pass" if self.marks >= 40 else "Fail"
        print(f"{self.name} - Marks: {self.marks} ({status})")

try:
    name = input("Enter Student Name: ")
    marks = int(input("Enter Marks (0-100): "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    s = Student(name, marks)
    t = Thread(target=s.show_result)
    t.start()
    t.join()

except ValueError as e:
    print("Error:", e)