from datetime import datetime
class student:
    def __init__(self,rollno,sname,marks):
        self.rollno=rollno
        self.sname=sname
        self.__marks=marks
        self.addmissiondate=datetime.today()

    def display(self):
        print("ROLLno",self.rollno)
        print("student name",self.sname)
        print("marks",self.__marks)
        print("addmission date",self.addmissiondate)

    def set_marks(self,marks):
        try:
            if marks<0 or marks>100:
                raise ValueError("marks should be in between o to 100")
            self.__marks=marks
        except ValueError as e:
            print(e)
        

    def get_marks(self):
        return self.__marks               

    def calculate_grade(self,marks):
        if marks>=90:
            return "A"
        if marks>=75 and marks<=85:
            return "B"
        if marks>=60 and marks<=74:
            return "C"
        if marks>=40 and marks<=59:
            return "D"
        else:
            return "fail"
s1=student(1,"abhi",20)
s2=student(2,"atharv",30)
s1.set_marks(-2)
s2.set_marks(80)
print(s1.get_marks())
print(s2.get_marks())
s1.display()
s2.display()

print("grade:",s1.calculate_grade(40))       
print("grade:",s2.calculate_grade(80))         