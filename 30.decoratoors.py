#this is the decorator
def new(func):
    def inside(a,b):
        if b==0:
            a,b = b,a 
        return func(a,b)
    return inside

def divide(a,b):
    return a/b

#build connection between decorator and divide function
divide = new(divide)

print(divide(5,0))


#we can also build connection like this way
#this is the decorator
def new(func):
    def inside(a,b):
        if b==0:
            a,b = b,a 
        return func(a,b)
    return inside

#build connection between decorator and divide function
@new
def divide(a,b):
    return a/b

print(divide(5,0))
