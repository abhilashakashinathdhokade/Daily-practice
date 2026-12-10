 #container class
class department:
    def __init__(self,name):
        self.name=name
        self.students=[]
    
    def add_student(self,student):
        self.students.append(student)

    def display_students(self):
        for s in self.students:
            print(s.name)



            

s1=student("abhi",99)
s2=student("harshu",99)
a1=meritstudent("abhi",50)
a1.show()
s1.set_marks(33)
s1.get_marks()
s1.display()
a1.display()

d=department("name")
d.add_student(s1)
d.add_student(s2)
d.display_students()