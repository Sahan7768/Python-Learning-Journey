#method overloading

class Calc:
    #this methed give answers when pass one,two,three parameters whatever
    def add(self,a=None , b=None, c=None):
        sum = 0
        if a!=None and b!=None and c!=None:
            sum = a+b+c 
            print(sum)
        elif a!=None and b!=None:
            sum = a+b+c 
            print(sum)
        else:
            sum = a
            print(sum)

myObj = Calc()
myObj.add(1) #when the one parameter
myObj.add(1,2) #when the two parameter
myObj.add(1,2,3) #when the three parameter