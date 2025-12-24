#init file import the auto when we import the folder name
#we import the all modules to the init file.and we can access entering  folderName.function
print("hello")

from .module1 import *
from .module2 import *
from .calculator import *

def func3():
    print("This is from init file")