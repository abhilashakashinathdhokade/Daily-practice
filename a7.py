# Student Encapsulation

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def display(self):
        print("name:", self.name)
        print("marks:", self.__marks)

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("invalid marks")

    def get_marks(self):
        return self.__marks


s1 = Student("abhi", 99)
s1.set_marks(88)
print("fetched marks:", s1.get_marks()
      )
s1.display()
