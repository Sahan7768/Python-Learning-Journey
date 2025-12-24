
lst = [3,7,5,9,1]

for i in lst:
    print(i)

#we can access separatly one by one any place
print(lst[2]) #we can't access set's element like this way
#the iterators can access set's element
print("------Iterator--------")

itr = iter(lst)
print(next(itr)) #we can access 1st element
print(next(itr)) #we can access 2nd element
print(next(itr)) #we can access 3rd element
print(next(itr)) #we can access 4th element

#we see the set element
st = {2,7,8,9,6,5}

itr1 = iter(st)
#we can access any number of element like this way
while True:
    try:
        print(next(itr))
    except StopIteration: #when all element are print then genarate this error.after break the loop
        break

