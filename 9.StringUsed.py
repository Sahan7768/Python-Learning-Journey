name ="Sahan Chandrapala"

# print full string
print(name)

# print character "C"
print(name[6])

# print "Chandrapala"
print(name[6:17])



s1 = "sahan "
s2 = "Chandrapala"
s3 = 22

# Concatinate tow String
print(s1 + " " + s2 + " " + str(s3))

# How to check special character in this string
print("han" in name)
print("han" not in name)

                                # STRING METHOD
                                
s4 = s1+s2
print(s4)
print(s4.upper()) #capital all letter
print(s4.lower()) #simple all letter
print(s4.title()) #first letter capitalize in every word
print(s4.capitalize()) #first letter capitalize in string

# find() and index() METHODS
name = "sahan chandrapala"


        #FIND METHOD
        
print(name.find('h')) #print index in character
print(name.find('l' , 3, 16)) #find index 3 to 16 including 'l' and print it index.'l' don't including in range print -1
print(name.rfind('n')) #checking strat to right side in the string

        #INDEX METHOD
        
print(name.index('a'))
#differt between FIND and INDEX methods.if we input not including character in string find method return -1.and index method display in error
# print(name.index('x')) 

        # CENTER,LJUST,RJUST METHOD
        
print(name.center(50))
print(name.ljust(50))
print(name.rjust(50))
# fill into space to special character
print(name.center(50, '-'))
print(name.ljust(50, '-'))
print(name.rjust(50, '-'))

        # STRIP METHOD
        
name = '----------sahan------------'

print(name)
print(name.strip()) #removming space character,including start and end
print(name.lstrip()) #removming space character,including left side
print(name.rstrip()) #removming space character,including right side

print(name.strip('-')) #removming '-' character,including start and end
print(name.lstrip('-')) #removming '-' character,including left side
print(name.rstrip('-')) #removming '-' character,including right side

        # STARTSWITH AND ENDSWITH

name = "Sahan chandrapala"

print(name.startswith('Sa')) #check name string starting in including character
print(name.startswith('ch' , 6)) #checking start in index 6

print(name.endswith('l')) #Eding character is 'l' or no.print true or false
print(name.endswith('a'))

        #REPLACE METHOD

name = "sahan , 22 , monaragala"

print(name)
print(name.replace(',', '-')) #replace ',' in to '-'

        #JOIN METHOD

x = 'sahan'
y = 'ABCD'

print(x.join(y)) 
print(" ".join(y))

name = ["sahan" , "kavindu" , "chandrapala"]
print(name)
print(" ".join(name))

        #SPLIT METHOD

name = "kavindu sahan chandrapala"

print(name)
print(name.split("a")) #divide by "a" charcter

name = "kavindu sahan chandrapala\n20 50 80 "
print(name)
print(name.split("a"))
print(name.split('\n')) # == print(name.splitlines())
print(name.splitlines())