
#print the list element using for loop
x = [1,2,3,4,5,6]
for num in x:
    print(num)

y = {'name':'sahan', 
    'age':23,
    'gender':'male'}

#print the keys in dictionary
print('KEYS in the dictionary ')
for i in y.keys():
    print('     *.' + i)

#print the values in dictionary
print('VALUES in the dictionary ')
for i in y.values():
    print('     *.' + str(i))

#print the element of the dictionary
print('ELEMENT in the dictionary ')
for i in y.items():
    print('     *.' +str(i))


#give the range to the for loop(this has a end point only)
print('when the for loop range has end point :')
for i in range(6):
    print(i)

#we can give the start point and end point of the we need 
print('when the for loop range has end and start point :')
for i in range(2,10):
    print(i)

#print the even numbers 1 to 10
print("Even numbers in 1 to 10 ")
for i in range(2,10,2):
    print(i)