# Static and Class Methods

class Student:
    count = 0

    def __init__(self):
        Student.count += 1

    @staticmethod
    def college():
        print("IMCC")

    @classmethod
    def show_count(cls):
        print("total:", cls.count)


Student.college()
s1 = Student()
s2 = Student()
Student.show_count()