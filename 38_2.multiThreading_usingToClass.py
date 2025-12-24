from threading import *
from time import *

class A(Thread):
    def run(self):
        for i in range(5):
            print("hello" ,current_thread().getName()) #we can get the thread name using current_thread().getName()
            sleep(0.3) 

class B(Thread):
    def run(self):
        for i in range(5):
            print("welcome",current_thread().getName())
            sleep(0.3)

obj1 = A()
obj2 = B()
obj1.start() #start not execute the any name it can execute the run method only,then we need to rename func to run
sleep(0.2)
obj2.start()
obj1.join()
obj2.join() #two class are finished run the execute the main thread
print("bye" ,current_thread().getName()) #this is the main thread of this,the we can execute this all are finished run