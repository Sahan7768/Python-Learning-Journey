#we have to import functools library for use the reduce function 
from functools import reduce

number = [1,2,3,4,5,6,7,8,9,10]

#reduce fuction do like add all the element in the list or somewhera
sum = reduce(lambda x,y: x+y, number )
print(sum)