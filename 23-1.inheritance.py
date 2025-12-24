#this is the single inheritance

#parent class 
print("\n----------SINGLE INHERITANCE------------")
class class1:
    def func1(self):
        print("this is from class1.func1")

#child class(sub class)
class class2(class1):
    def func2(self):
        print("this is from class2.func2")

c2 = class2() #create object for class2
c2.func2() #we can access func2 method using c2 object
c2.func1() #we can also access func1 method using c2 object,becuase class2 inherit class1

print("\n----------MULTIPLE INHERITANCE------------")
#multiple inheritance
class class3:
    def func3(self):
        print("this is from class3.func3")

class class4:
    def func4(self):
        print("this is from class4.func4")

class class5(class3, class4):
    def func5(self):
        print("this is from class5.func5")

c5 = class5() #create object for class5
c5.func5() #we can access func5 method using c5 object
c5.func4() #we can also access func4 method using c5 object,becuase class5 inherit class4
c5.func3() #we can also access func4 method using c5 object,becuase class5 inherit class3

print("\n----------MULTIPLE INHERITANCE------------")
#multiple inheritance
class class6:
    def func6(self):
        print("this is from class6.func6")

class class7(class6):
    def func7(self):
        print("this is from class7.func7")

class class8(class7):
    def func8(self):
        print("this is from class8.func8")

c8 = class8() #create object for class5
c8.func8() #we can access func8 method using c8 object
c8.func7() #we can also access func7 method using c8 object,becuase class8 inherit class7
c8.func6() #we can also access func6 method using c8 object,becuase class7 inherit class6