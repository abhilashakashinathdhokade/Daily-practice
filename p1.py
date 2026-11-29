#user input
name=input("enter name")
marks=int(input("enter marks"))

print("name:",name)
print("marks",marks)


#OOP
class student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks

s1=student("abhi",99)
print(s1)        