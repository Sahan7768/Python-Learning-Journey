# we have the so many metacharacters,some of this are,
    # \   => single a special sequence
        # \d => 0-9
        # \w => A-Za-z0-9
        # \W => not \w (" ", '@', '?', '$', .....)
        # \s => white space (" ")
        # \S => not \s (6, n, A, @, T, 3, ........)
    # []  => a set of characters
    # .   => any character
    # ^   => start with
    # $   => end with
    # *   => zero or more occurrences
    # +   => one or more occurrences
    # {}  => exactly the specified number of occurrences
        # {n}         =>  exact occurrence
        # {min,max}   =>  min max occurrences
        # ?           =>  0 or 1 occurrence


# we have to import the "re" modules befor work
import re

# \d => 0-9
str = "% Hello @ sahan % , 0760843065"
y = re.findall('\d', str)
print(y)

# \w => A-Za-z0-9
y = re.findall('\w', str)
print(y)

# \W => not \w (" ", '@', '?', '$', .....)
y = re.findall('\w', str)
print(y)

# \s => white space (" ")
y = re.findall('\s', str)
print(y)

# \S => not \s (6, n, A, @, T, 3, ........)
y = re.findall('\S', str)
print(y)

# we can filter the any number of characters in the word
str = "% Hello10 , 0760843065"
y = re.findall('\w\w\w\w\w\d\d', str)
print(y)

#we can give the like this also
str = "% Hello10 , 0760843065"
y = re.findall('\w{5}\d{2}', str)
print(y)

# we can filter number of characters also
str = "% Hello10 , 0760843065"
y = re.findall('\w{2,10}', str)
print(y)

# we can filter the one or more occurrence
str = "% Hello10 , 0760843065"
y = re.findall('\w+', str)
print(y)

# we can filter the zero or more occurrence
str = "% Hello10 , 0760843065"
y = re.findall('\w*', str)
print(y)

# we can filter the zero or one occurrence
str = "% Hello10 , 0760843065"
y = re.findall('\w?', str)
print(y)

# we can filter beging of the sentence
str = "Hello10 , 0760843065"
y = re.findall('^\w', str)
print(y)

# we can filter end of the sentence
str = "Hello10 , 0760843065s"
y = re.findall('\w&', str)
print(y)