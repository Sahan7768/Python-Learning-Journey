#during the one function run we can run another function with previous function
#first we must import the threading module 
#after we need to create separate trades for functions 
import threading
from time import sleep


def func1():
    for i in range(5):
        print("good")
        sleep(1) #during 5 loop first good print the 1s sleep the again print.

def func2():
    for i in range(5):
        print("bye")
        sleep(1) #first good print the execute the funn2 because t2.start() call the finished func1 execute 0.2s,then bye print again sleep 1s in func2

#create thread for func1 and func2
t1 = threading.Thread(target = func1) #for func1
t2 = threading.Thread(target = func2) #for func2

t1.start()
sleep(0.2) #add the 0.2s delay,the func1 start then sleep 02s the call the func2
t2.start()
#then we can see two functions are run together but don't work correctly
#therefor we need to add delay between func1 and func2
#before we must import the time module sleep method