import pickle

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def display(self):
        print(self.name)
        print(self.age)


#pickle the class

# person_obj = Person("sahan", 22)

# with open("class.pickle", "wb")as f:
#     pickle.dump(person_obj, f)


#unpickling class data
with open("class.pickle", "rb")as f:
    person_data = pickle.load(f)

person_data.display()