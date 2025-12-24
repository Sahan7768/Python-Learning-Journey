#list is the MUtable data type
#initiolized Empty LIST 
#we can change the values during run
list1 = []
list2 = list()

print(type(list1))
print(type(list2))

#we can give the any data type information in thto the list

#access the element of the list element
my_list = ["sahan", 22 , "kavindu", 25 ,False ,33]

print(my_list[0]) #print the first ekement of the list
print(my_list[-1]) #print the last element of the element

#we can print the range in list
print(my_list) #print the all element list
print(my_list[:]) #print the all element list
print(my_list[:2]) #print to index two
print(my_list[2:]) #print forword from index 2
print(my_list[1:4]) #print intdex 1 to index 4
print(my_list[0:3:2]) #print the index 0 to 3.like index 0 print next print nidex 2
print(my_list[::2]) #print the like index 0 print next print nidex 2

#two diamentional list
my_list = ["sahan", 22, 22, 33, "kavindu", 25, 25, 25 ,False ,[33,"Chandrapal"]]

print(my_list) #print two diamentional list
print(my_list[9][0]) #print the second list index 0 element

#cahnge the element of the list
my_list[2] = "Sagara"

#add the element in the list end of the list (using the APPEND  method)
my_list.append("sunil")
print(my_list)
# we can't add more element in the list using append method
# then we used the EXTEND method for it

my_list.extend(["kamal","nimal","sarath"])
print(my_list)

#we can insert element to the list using INSERT method
#add beging of the list
my_list.insert(0,"sssss")
print(my_list)

#add specific index to the list
my_list.insert(3,"ddddd")
print(my_list)


#we ca remove the element usin POP and REMOVE method.this is use the index for the parameter
my_list.pop(0)
print(my_list)
my_list.pop(5)
print(my_list)

#we can remove the all elmenet in list Using CLEAR method.this is use element values for the parameter
my_list.remove(22)
print(my_list)
my_list.remove("ddddd")
print(my_list)

#we can get the length of list using the LEN method
print("Length of the list : " + str(len(my_list)))

#we can get the index number in the list used the INDEX method
print("index of the element 25 : " + str(my_list.index(25)))

#we can get a count of the element.use the COUNT method
print("count of the 25 : " + str(my_list.count(25)))
print(my_list)
