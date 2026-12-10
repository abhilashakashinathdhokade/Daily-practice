from threading import Thread
from time import sleep
def even():
    for i in range(1,10):
        if i%2==0:
            sleep(2)
            print(i)
            
def odd():
    for i in range(1,10):
        if i%2!=0:
            sleep(2)
            print(i)

def sub(a,b):
    print("div",a-b)


t1=Thread(target=even,)
t2=Thread(target=odd,)
t3=Thread(target=sub,args=(10,5))

# t1.start()
# t2.start()
# t3.start()


# t1.join()
# t2.join()
# t3.join()

t1.run()
t2.run()
t3.run()