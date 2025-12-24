#nomaly we create function geting argument
def student(name, subject, marks):
    print("name = ",name)
    print("subject = ",subject)
    print("marks = ",marks)

student('sahan','maths', 88 )
print("\n-----------------------------------------------")
#this is a three parameters required function,so we canot call the this function without any values
#then we used the defualt values for it
def func1(name, subject = "maths", marks = 55):
    print("name = ",name)
    print("subject = ",subject)
    print("marks = ",marks)

func1("sahan", "science", 77)
print("-----------------------------------------------")
func1("kavindu", "ICT") #because marks has defualt value it can't make any error
print("-----------------------------------------------")
func1("Chandrapala") #because subject and marks has defualt value it can't make any error
#But we miss the all value,then make the error because name is't defualt value

print("\n-----------------------------------------------")
#we can give the two or more values to the one paramenter by using * to the infront of the parameter
def func2(name, *subject):
    print("name : ", name)
    print("subject : ", subject )

func2('sahan', 'maths', 'ICT') #maths and ICT both assign the subject parameter because we add the * symbol

print("\n-----------------------------------------------")
#we can also add the dictionary by using ** infront of the parameter
def func2(name, **subject):
    print("name : ", name)
    print("subject : ", subject )

func2('sahan', maths=87, ICT=55)

print("\n-----------------------------------------------")
#we can print also like this
def func2(name, **subject):
    print("name : ", name)
    for key,value in subject.items():
        print("\t",key, " = ",value)

func2('sahan', maths=87, ICT=55)