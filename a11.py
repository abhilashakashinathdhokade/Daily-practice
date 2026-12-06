# Constructor and Destructor

class Student:
    def __init__(self):
        print("obj created")

    def __del__(self):
        print("object destroyed")


s = Student()
del s