#we store one data type in onetime
#we need to use the array we need to import the array

        #character      -  'c'
        #usincode       -  'u'
        #signed short   -  'h'
        #unsigned short -  'H'
        #signed int     -  'i'
        #unsigned int   -  'I'
        #signed long    -  'l'
        #unsigned long  -  'L'
        #Float          -  'f'
        #Double         -  'd'

from array import *
x = array('i',[1,2,3,4,5,6])
print(x)

#we can add the elemnt to the array
#only we can add the one element by using the append function
x.append(7)
print(x)

#we can add the more element using extend function
x.extend([8,9,10])
print(x)

#we can add for the specific elemnt like this.
x.insert(2,50)
print(x)

#we can remove last elemeny in defualt and it used the element index number using pop
x.pop()
print(x)
x.pop(2)
print(x)

#we can remove the element by using element value in remove function
x.remove(7)
print(x)

#we can join the two arrays like this
#we need to joing two array thir will be same data type
y = array('i', [11,22,33,44,55,66])
z = x+y
print(z)

#we can access the separate element like this way
for i in range(8):
    print(x[i])