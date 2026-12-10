


import threading
from time import sleep

count=0
lock=threading.Lock()
def task1():
    global count
    for i in range(1,101):
        with lock:
            count+=1


t1=threading.Thread(target=task1,)
t2=threading.Thread(target=task1,)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)
















