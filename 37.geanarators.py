
#create simple genarator
def test():
    yield 4 #create a genarator yield

y = test() #create object for print the genarator value
print(next(y))


#we can genarate a list also like this way
def test1(lst):
    for i in lst:
        yield i
y = test1([2,1,4,78,5,3])
print(next(y)) # we can access the first genarator calu
print(next(y)) # we can access the second genarator calu
print(next(y)) # we can access the third genarator calu


#see the genarte the fibanachi serise using genarator
print("__________fib seriese___________")
def fib():
    a,b = 0,1 # we must give the fib serise first and second element for genarate fib serise
    while True:
        c = a+b
        yield a
        a,b = b,c #we must assign the previous a to b and b to c

x = fib()
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))