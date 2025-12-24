# positional argument
def student_info(name, age):
    print(f'my name is {name}. And my age is {age} ')

student_info('sahan', 23) 

# keyword argument 
def student_info1(name1, age1):
    print(f'my name is {name1}. And my age is {age1} ')

student_info(age = 23 , name = "sahan") 

# we can used the both positional and keyword argument together
# we must used to first positional arguments
def student_info1(name1, age1):
    print(f'my name is {name1}. And my age is {age1} ')

student_info( "sahan", age = 23) 

# Default argument
def student_info(name, age=15):
    print(f'my name is {name}. And my age is {age} ')

student_info("sahan")  # we can also give this place to age 

# Variable length argument
def t_mark(*args): # "*" Represent the the variabel type is defualt tuple
    total = 0
    for mark in args:
        total = total+mark
    print(total)

t_mark(87,98,88)

#we have to pass the keyworded argument by using "**" to the infront of the variable
def t_mark(**kwargs): # "**" Represent the the variabel type is defualt dictionary
    for sub,mark in kwargs.items():
        print(sub,mark)

t_mark(maths=87,science=98,sinhala=88)





