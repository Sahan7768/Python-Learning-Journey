import os

# we can see the current work directery like this way
print(os.getcwd())

# we can change directory like this way
os.chdir(r'F:\course\python\practicle')
print(os.getcwd())

# we can see files and folders
print(os.listdir())

# we can create folder or new file like this
# os.mkdir('new')

# we can delete the empty folders like this way
# os.rmdir('new')

# we can get all methos of the os module 
print(dir(os))

# we can see the length of methods
print(len(dir(os)))

# we can see the some deatails 
print(help(os.DirEntry))