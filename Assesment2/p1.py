# #user input
# name=input("enter name")
# marks=int(input("enter marks"))

# print("name:",name)
# print("marks",marks)


# #OOP
# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks

# s1=student("abhi",99)
# print(s1)        


# #OOP
# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks
        
     
#     def display(self):
#         print("name:",self.name)
#         print("marks:",self.__marks)

#     def set_marks(self,marks):
#         if marks>=0 and marks<100 :
#             self.__marks=marks
#         else:
#             print("invalid marks")
#     def get_marks(self):
#         return self.__marks

#     def show(self):
#         print("normal student")
# #inheritance
# class meritstudent(student):
#     def schlorship(self):
#         print("i got schlorship")
#     def show(self):
#         super().show()           #super()
#         #print("merit student")   #Method overriding
# #container class
# class department:
#     def __init__(self,name):
#         self.name=name
#         self.students=[]
    
#     def add_student(self,student):
#         self.students.append(student)

#     def display_students(self):
#         for s in self.students:
#             print(s.name)



            

# s1=student("abhi",99)
# s2=student("harshu",99)
# a1=meritstudent("abhi",50)
# a1.show()
# s1.set_marks(33)
# s1.get_marks()
# s1.display()
# a1.display()

# d=department("name")
# d.add_student(s1)
# d.add_student(s2)
# d.display_students()

#Operator overloading means giving an operator such as + a special meaning for our objects.
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Number(10)
n2 = Number(20)

print(n1 + n2)


#static method
class student:
    @staticmethod
    def college():
        print("IMCC")
student.college()              


#class method
class student:
    count=0

    @classmethod
    def show_count(cls):
        print("total:",cls.count)
student.show_count()        


#destructor
class student:
    def __init__(self):
        print("obj created")
        
    def __del__(self):
        print("object destoryed")
s=student()
del s


#modules

#math module
import math

print(math.sqrt(25))
print(math.factorial(5))
print(math.ceil(3.2))
print(math.floor(3.9))
print(math.pi)


#random

import random

print(random.randint(1,100))   #random integr
print(random.random())         #random decimal

names=["abhi", "harshu","amit"]
print(random.choice(names))


#datetime module

from datetime import datetime

print(datetime.today())

#Map, filter and reduce

