#we have to one line of function then we can used lambda function for it

#this is a lambda function
area = lambda x : x*x
print("Area if squir : " + str(area(5)))

#we can pass one or more parameters in to the lambda function
area1 = lambda x,y : x*y
print("Area if rectangle : " + str(area1(5,6)))


#we can find the price of apple using lambda function
def apple(unit_price):
    return (lambda number_of_apples : number_of_apples*unit_price)

x = apple(10) #call the apple function
print(x(20)) #call the lambda function