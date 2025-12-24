#we can't create OBJECT for the abstract class
#we need to import abc module for the use abstract class

from abc import ABC,abstractmethod #ABC - abstract base class

class Phone(ABC):
    @abstractmethod
    def func(self):
        pass #not include the anything the we used the pass keyword for the miss the error

class Samsung(Phone):
    def func(self):
        pass

# obj = Phone() #can't create object for abstract class
# obj2 = Samsung() # we can't create the object for this,beacuse Phone class inherit the Samsung class

obj2 = Samsung() #we can used the abstract class using method overriding concept
