#__name__ is current module __main__

def add(a,b):
    return a+b


#we can't access this from another module,because this is access only __name__ == __main__
if(__name__ == '__main__'):
    print(add(5,6))
    print(__name__)



