#when we create the function we start def to define the function
def func1(arg1):
    print(arg1)

func1('hello sahan') #call the func1 function

#add two numbers using function
def sum(num1, num2):
    sum = num1 + num2
    print('sum of the two numbers : ' + str(sum))

sum(5,6) #call the sum function

print("---------------------------------------------------")

#find the AREA and PERIMETER of the rectangle using function
def func2(length, width):
    perimeter = 2*(length + width)
    area = length*width
    print("perimeter of the rectangle : " + str(perimeter))
    print("arear of the rectangle : "+ str(area))

func2(20, 10) #call the func2 function
func2(2, 1)