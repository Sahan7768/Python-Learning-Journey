# we can filter gmail like this using metcharacters

import re
print("__________FINDALL function_________________")
txt = "my gmail is kavindusahan821@gmail.com and her gmail is sshanika@gmail.com"
gmail = re.findall('\w+@gmail.com', txt)
print(gmail)

#we can get the word of start with 'a'
a = re.findall('\wa\w+', txt)
print(a)

print("__________SEARCH function_________________")

# WE have to search the word we can do it using re.search() function
search = re.search('sahan', txt)
print(search) #<re.Match object; span=(19, 24), match='sahan'>
print(search.span()) #we can output the index number of the search result (19, 24)
print(search.string) #we can see the include search result sentence (my gmail is kavindusahan821@gmail.com and her gmail is sshanika@gmail.com)

print("__________SPLIT function_________________")
# we can divided any place using split() function
txt = "my gmail is kavindusahan821@gmail.com and her gmail is sshanika@gmail.com"
divided = re.split('\s', txt)
print(divided) # we can see the divided by space and grt output to the list
divided = re.split('a', txt) # we can divided by 'a'
print(divided)

divided = re.split('\s', txt,1) # we can divided by first space like this,we can give the numbers of divided spaces
print(divided)


print("__________SUB function_________________")
txt = "my gmail is kavindusahan821@gmail.com and her gmail is sshanika@gmail.com"
replace = re.sub('\s','@', txt) # we can replace ' ' by @ mark
print(replace) # we can see output(my@gmail@is@kavindusahan821@gmail.com@and@her@gmail@is@sshanika@gmail.com)

#we can limit it like this
replace = re.sub('\s','@', txt, 2) # we can replace ' ' by @ mark.we can limit the first wo spaces
print(replace)

#we can repplace word also
replace = re.sub('g\w{4}','email', txt) # we can replace word also this
print(replace)