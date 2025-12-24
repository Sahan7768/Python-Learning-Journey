
 
lst1 = ["sahan", 30, "Kavindu", 50, "Chandrapala" ,False, [9,8,7,4]]  #create list
lst2 = list((2, 3, 4, 5, 6))  #create list

print(type(lst1))
print(type(lst2))

print(lst1) #print list
print(lst2) #print list

print(lst1[2]) #print kavindu
print(lst2[-1]) #print 6

print(lst1[2:]) #start index umber 2
print(lst2[2:4]) #start index 2 and end index 4

print(lst1[1:5:2]) #start index 1 and end index 5.print 2 by 2

print(lst1[6][2]) #Two diamentional list data print

lst1[3] = "Shanika"

print(lst1)

# Add element into list END
# used APPEND, EXTEND, INSERT methods

        # APPEND METHOD
lst1.append("monaragala") #add element into list end.Also add one element in to a time
print(lst1)

        # EXTEND METHOD

lst2.extend(["saman", "sagara"]) #Add more element into list end a one time
print(lst2)

# Add element anywhre into list

        #INSERT METHOD

lst2.insert(0 , "HELLO") # add element in 0 index
print(lst2)

lst2.insert(3 , "WORLD") # add element in 3 index
print(lst2)

# Remove element from list
# Used POP and REMOVE method

        # POP METHOD

lst2.pop(0) # Rmoving 0 index value
print(lst2)

        # REMOVE METHOD

lst2.remove(5) # Rmoving 5
print(lst2)

lst2.remove("saman") # Rmoving saman value from list
print(lst2)

        # CLEAR METHOD

# lst2.clear() # clear list
# print(lst2)

print(len(lst2)) # get length in list