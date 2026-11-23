#decoretor
def decorator(fun):
    def wrapper():
        print("Before function execution")
        fun()
        print("After function execution")
    return wrapper
@decorator
def say_hello():
    print("Hello!")
say_hello()  



#Fibonacci series using generator- yeild and next()
def fibonacci(n):
    a, b= 0,1
    for i in range(20):
        yield a
        a, b = b, a+b

def main():