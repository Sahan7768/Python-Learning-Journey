#filter Function

#get the even number using filter function
number = [1,2,3,4,5,6,7,8,9,10]

def even(x):
    return x % 2 == 0

y = list(filter(even,number))
print(y)

#get the even number using filter function and lambda function
number = [1,2,3,4,5,6,7,8,9,10]
y = list(filter(lambda x: x % 2 == 0,number))
print(y)
