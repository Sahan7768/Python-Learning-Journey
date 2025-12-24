#dictionary one element has two data(key and value)

my_dict = {'name':'kamal', 'age':20, 'city':'kandy'}
students = {80:'kamal', 81:'saman', 82:'sunil'}

#print  the dictionares and it's types
print("this is the type of the my_dict : " + str(type(my_dict)))
print("my_dict : " + str(my_dict))
print("this is the type of the studetns dict : " + str(type(students)))
print("Students : " + str(students))

#we can access separate values caling it's key
print("dispaly age value : " + str(my_dict['age'])) 
print(my_dict.get('age')) #we can also access this way

#we can change the element values using this way
my_dict['age'] = 23 
print("after update age value : " + str(my_dict))

#we can add multiple element by Using UPDATE method
students.update({83:'sahan', 84:'kavindu'})
print("After add multiple keys,Students dict : " + str(students))

#we can remove element using DEL key 
del my_dict['age'] #both key and values are removed
print("after delete AGE element dict : " + str(my_dict))

#we can also used POP method to remove element
students.pop(80)
print('after remove city element dict : ' + str(students))

#we can also access the pop element by using POP method like this way
print('this is the 81 student name(removed element value) : ' + str(students.pop(81)))

#when we are trying to remove not include element in the dict,we can display the message also using POP method
print('trying to remove 83 element : ' + str(students.pop(83 , 'Not found'))) #wen the element in the dict
print('trying to remove 87 element : ' + str(students.pop(87 , 'Not found'))) #when the element not in the dict

#we can clear all the element onece using CLEAR method
students.clear()
print('after Clear the students dict : ' + str(students)) 


