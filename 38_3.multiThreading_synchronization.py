#we can access the only one method using two thread,get e runtime errors to the it
#we can see it 
import time
from threading import *
import threading #for print the thread name

# def display():
#     for i in range(3):
#         print(threading.currentThread().name)
#         time.sleep(0.5)

# t1 = Thread(target = display)
# t2 = Thread(target = display)

# t1.start()
# t2.start()          #not print the our way.its random


#we can fix it like this way
# acquire() - lock the untill one execute
# release() - release to the access anothe threa

lock = Lock()

def display1():
    lock.acquire()
    for i in range(5):
        print(threading.currentThread().name)
        time.sleep(0.2)
    lock.release()
    
t3 = Thread(target = display1)
t4 = Thread(target = display1)

t3.start()
t4.start() 

#we can see the,thread1(t3) finished execute the thread2(t4) execute