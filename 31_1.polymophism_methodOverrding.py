#VARIABLE OVERRIDE
class Parent1:
    x = 20
    y = 999

class Child1(Parent1):
    x = 100

myObj1 = Child1()
print(myObj1.y)  #normly call this way
print(myObj1.x) #override the Parent1.x bt Child1.x

#METHOD OVERRIDING
class Parent:
    def func2(self):
        print("this is parent class func2")
    
    def func(self):
        print("this parent class func method")

class Child(Parent):
    #parent class func method override by this function
    def func(self):
        print("this is Parent class func override func method ")

myObj = Child()
myObj.func2() #this is normaly call the Parent class func2 because only it has func2 method
myObj.func() #this access the Child class func method,then it is called Parent class func menthod override by Child class func method