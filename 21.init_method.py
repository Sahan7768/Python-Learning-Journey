#init method is the constructor of the class
#this method automaticaly run the every times we create the object.and automaticaly do what include inside init method

class student:
    def __init__(self): #without parameter constructer
        print("hello")

st1 = student() #becuase constructor have not requeirs the parameter the we dont give the values during the create object

print("------------------------------------------------")
class student1:
    def __init__(self,name): #requeirs the one paramter
        print("name is : ",name)

st2 = student1("sahan") #Give the one values in create object,becuase init method reuaired

print("------------------------------------------------")
class student2:
    def __init__(self,name,age): #requeirs the two paramter
        self.name = name
        self.age = age

st3 = student2("sahan",22) #Give the two values in create object,becuase init method reuaired
#we can access the st3 datas like this
print("st3 name is : " ,st3.name)
print("st3 age is : " ,st3.age)

st4 = student2("kavindu",32) #Give the two values in create object,becuase init method reuaired
#we can access the st3 datas like this
print("st4 name is : " ,st4.name)
print("st4 age is : " ,st4.age)

