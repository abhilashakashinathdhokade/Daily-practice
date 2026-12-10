# # try:
# #     marks=int(input("enter marks:"))
# #     if marks<0 or marks>100:
# #         raise ValueError("marks should be in between 0 to 100")
# # except ValueError as e:
# #     print(e)

# # else:
# #     print("marks:",marks)

# # try:
# #     age=int(input("enter age"))
# #     if age<18:
# #         raise ValueError ("age should be grater than 18")
# # except ValueError as e:
# #     print(e)

# # else:
# #     print("Adult")
# # finally:
# #     print("barkya")                   

# from threading import Thread
# from time import sleep
# def even():
#     for i in range(1,10):
#         if i%2==0:
#             sleep(2)
#             print(i)
            
# def odd():
#     for i in range(1,10):
#         if i%2!=0:
#             sleep(2)
#             print(i)

# def sub(a,b):
#     print("div",a-b)


# t1=Thread(target=even,)
# t2=Thread(target=odd,)
# t3=Thread(target=sub,args=(10,5))

# # t1.start()
# # t2.start()
# # t3.start()

# # t1.join()
# # t2.join()
# # t3.join()

# t1.run()
# t2.run()
# t3.run()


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
















