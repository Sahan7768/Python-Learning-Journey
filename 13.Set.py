
#LIST and TUPLE are orded data list
my_list = ["kamal", 22, "nimal", False,20]
my_tuple = ("kamal", 22, "nimal", False,20)

print(type(my_list))
print("LIST : " + str(my_list) + "\n")
print(type(my_tuple))
print("TUPLE : " + str(my_tuple) + "\n")

#SET is the unorded Collection
#we can create SET likr under 
#set have only unique values.not have Duplicate values.because of this reason ignore duplivate values
#we can't used the index for access the element

my_set = {"kamal", 22, "nimal", False,20 ,20}
my_set2 = set(my_list) #we also can use the set method

print(type(my_set))
print("SET : " + str(my_set))
print(type(my_set2))
print("SET2" + str(my_set2))

#mathermatical operaters using set [Usino, Intersection, Difference]

a = {1,2,3,4,5,6,7}
b = {5,7,8,6,10}

#all element in a and b sets.without duplicate values
print("union set is : " +str(a.union(b)))
print("union set is : " +str(b.union(a))) #both are same

#common element of the a and b sets.
print("intersection set is : " +str(a.intersection(b)))
print("intersection set is : " +str(b.intersection(a)))

#element of a but not in b
print("a Difference b : " + str(a.difference(b)))
#element of b but not in a
print("b Difference a : " + str(b.difference(a)))

#we can add the element using The ADD method
#we can't prediction to the what place add because it add anywhere of set
#we can't add the more element in using ADD method.it use to add one element of the set
my_set.add("sahan")
print("ADD the element : " + str(my_set))
# my_set.add([999, 5555]) we cant do that
# print("ADD the list to the set : " + str(my_set))

#we use the add multiple values using UPDATE method
my_set.update(['kavindu', 'Chandrapala'])
print("After using Update method : " + str(my_set))

#we can use the REMOVE method fot remove the element
#we try to remove not include element of the set got the error
my_set.remove("kamal")
# my_set.remove("saman") we got the error
print("After remove the Kamal : " + str(my_set))

#we can also use the discard method fot remove the element
#we try to remove not include element of the set got the previous set
my_set.discard("saman") #we not got the error
print("After discard the saman : " + str(my_set))

#we also used the POP method to remove the element but we can't give the removed value for the it.it remove random value from set
my_set.pop()
print("After pop the element : " + str(my_set))

#we can use the CLEAR method for the remove all element once
my_set.clear()
print("After clear the set : " + str(my_set))