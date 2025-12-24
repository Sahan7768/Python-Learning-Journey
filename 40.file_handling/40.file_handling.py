#this is the read mode
#read only mode.this read the all the lines to the once

import os

x = open('test.txt', 'r')
print(x.read())
x.close() #we apen file,we must close it

print("\n_______read line by line__________")
#read only one line in file
x = open('test.txt', 'r')
print(x.readline(), end = '') #read first line only,but print free line.then we add the end='' for miss it
print(x.readline(), end = '') #read second line 
print(x.readline()) #read third line
x.close() #we apen file,we must close it

print("\n_______read all lines like list__________")
#read all lines in flist
x = open('test.txt', 'r')
print(x.readlines())
x.close() #we apen file,we must close it

#we can used the with block,their are no close tag it automaticaly clolsed when we out the with block
with open('test.txt', 'r') as x:
    print(x.read()) #no need to add the close tag


#this is the write mode

#befor we write we need to open it and all work finish we need to close the open file
# x = open('test.txt', 'w')
# x.write('hello world') #when we write  somthing to the file using 'write' mode,before file includents are erase and replace the write think
# x.close()


#we need to write somthing to the no anything erase we open the APPENED => 'a'  mode 
x = open('test.txt', 'a')
x.write('\nThis is from append mode') #then we can write somthing 
x.close()

#we open the file from new name.then new empty file create like this
x = open('sahan.txt', 'w')  #create the new file 

#we canopen the image also like this
x = open('1.jpg', 'rb') #rb is the read binary
# print(x.read())

#we can file rename,see size,remove the file by using   OS module
#first we need to import the os module

#we can remove file like this way.
# os.remove('sahan.txt')

#we can rename file like this way
# os.rename('new.txt','test.txt')

#we can check the file is include or not
print(os.path.exists('test.txt')) #file is existing ,then print TRUE

#we can get path of the file like this way
print(os.path.abspath('test.txt'))

#we can get size of the file like this way
print(os.path.getsize('test.txt')) #display the count of element in the file


