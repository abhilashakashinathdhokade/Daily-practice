# Inheritance and Department Class

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print("normal student")


class MeritStudent(Student):
    def scholarship(self):
        print("i got scholarship")

    def show(self):
        super().show()
        print("merit student")


class Department:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for s in self.students:
            print(s.name)


s1 = Student("abhi", 99)
s2 = Student("harshu", 95)
m1 = MeritStudent("abhi", 90)

m1.show()
m1.scholarship()

d = Department("Computer")
d.add_student(s1)
d.add_student(s2)
d.display_students()