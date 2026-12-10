try:
    marks=int(input("enter marks:"))
    if marks<0 or marks>100:
        raise ValueError("marks should be in between 0 to 100")
except ValueError as e:
    print(e)

else:
    print("marks:",marks)

try:
    age=int(input("enter age"))
    if age<18:
        raise ValueError ("age should be grater than 18")
except ValueError as e:
    print(e)

else:
    print("Adult")
finally:
    print("barkya")                   


