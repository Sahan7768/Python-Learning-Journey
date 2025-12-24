#Method Overriding

#parent class 
print("\n----------SINGLE INHERITANCE------------")
class class1:
    def func1(self):
        print("this is from class1.func1")

#child class(sub class)
class class2(class1):
    def func2(self):
        print("this is from class2.func2")
    
    def func1(self):
        print("this is from class2.func1")

c2 = class2() #create object for class2
c2.func2() #we can access func2 method using c2 object
c2.func1() #class1 func1 override by class2 func1
