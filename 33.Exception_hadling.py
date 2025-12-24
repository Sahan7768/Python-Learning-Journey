#we use exception for reduce runtime errors

a = int(input("Enter first number : "))
b = int(input("Enter second number : ")) #user give the "0" the make the error,we can used the exception haddling for this
print(a/b)
print("Befor user eneter 0 for second number,then this not print") #we use the "try except for miss it"


#we can used the TRY for it
try:
    c = int(input("Enter first number : "))
    d = int(input("Enter second number : "))   
    print(c/d)
except:
    print("somthing went wrong")

print("this print befor user enter wrong input")


#we can used the TRY for it and get real output like this 
try:
    c = int(input("Enter first number : "))
    d = int(input("Enter second number : "))   
    print(c/d)
except Exception as e:
    print("somthing went wrong " ,e)
finally:  #user enter anything but execute the include of finally
    print("this print befor user enter wrong input")


