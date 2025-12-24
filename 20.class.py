#we can create simple class this way
class phone:
    #without parameter function
    def say(self): #self is defualt it write this way
        print("hello")
    
    #with parameter fuction
    def func1(self,name):
        print("hello",name)
    
    def func2(self,name): #self is defualt it write this way
        self.x = name
        print("hello",name)

p1 = phone() #create an object to the access the phone class

p1.say() #call the method of say inside phone calss 
p1.func1("nokia") #func1 requist the parameter we have send the parameter for it.


#we can access variable name inside of func2 method,becuse we use create the variable by using self.name
#we not use self.name the we can't access the name variable 
p1.x = 'sony'
p1.func2(p1.x)


