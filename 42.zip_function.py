
# we can combine 2 list like this using ZIP()function,we can get output also list
names = ['nimal','kamal','saman']
age = [22, 33, 44]
details = list(zip(names,age))
print(details)

# we can get output list,set,dict also before do??
names = ['nimal','kamal','saman']
age = [22, 33, 44]
details = tuple(zip(names,age))
print(details)

# but we can't create dict combinning three or more list,sets or anything
# because dict has key and value only

# we can also unzip like this
unzip = list(zip(*details))
print(unzip)
