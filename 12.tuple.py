#TUPLE is the immutable data type(During run we can't assign the any value for the element)

#we can create tuple like this 
my_tuple = ()
my_tuple2 = tuple()

print(type(my_tuple))
print(type(my_tuple2))

#we can also used the method and anythig we do with LIST for the tuple
#only we can't edit the values during run

#we can covert list to the tuple
my_list = ["sahan", 23, 54, "kavindu"]
print("\n" + str(type(my_list)))
print(my_list)
tuple1 = tuple(my_list)
print(type(tuple1))
print(tuple1)

