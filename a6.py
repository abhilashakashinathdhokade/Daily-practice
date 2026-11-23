#fibonacci using generator

def fibonacci(n):
    a,b = 0,1
    while True:
        yield a
        a,b = b, a+b

gen = fibonacci(10)
for i in range (10):
    print(next(gen))        

a=[1,2,3,4,5]
print(a)
a.append(6)


def fun():
    print("good morning")
fun()

def fun():
    return "good morning"
message = fun()
print(message)

def fun(name):
    return "good morning" + name
print(fun("abhi"))


#keywod arguments