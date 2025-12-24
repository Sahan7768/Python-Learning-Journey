#WE CAN CREATE private variable this way

class myClass:
    x = 10 #this is the public variable
    __y = 20 #this is the private variable
    
    def display(self):
        return self.__y
    
myObj1 = myClass()
print("this is the public variable : " ,str(myObj1.x)) #we can access public variable this way
# print(myObj1.y) #WE can't access this way to the private variable(this make the error)

#if we want to access private variable.we access public method it can be return private variable
y = myObj1.display()
print("this is the private variable : ", y)


#WE CAN CREATE private method this way
class MyClass:
    def func1(self):
        print("This is the public Method")
        self.__func2() #we can access private method in this method
    
    def __func2(self):
        print("This is the private variable")

myObj2 = MyClass()
myObj2.func1() #we can access public method like this
# myObj2.__func2() #we cant dirrect access private variable this way


