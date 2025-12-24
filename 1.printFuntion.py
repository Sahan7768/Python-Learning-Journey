# Print Statement

print("1.Hello\nWorld")
print("2.Hello\rWorld")
print("3.Hello\tWorld")
print("4.Hello\bWorld")
print("5.Hello\fWorld")

name = "sahan"
age = 22
score = 88.55

print(name, end=' ')
print(age, end=' ')
print(score, sep='\n')

print(name, age, score, sep= '\t')

# Formatted printed
nm, ag, scr = "Kavindu",22,88.55

# His name is sahan.He is 22 years old, and his score is 88.55
print("His name is " + nm +". He is "+str(ag) + "years old, and his score is " + str(score))

# His name is sahan.He is 22 years old, and his score is 88.550
print("His name is %s. He is %d years old, and his score is %.3f" %(nm, ag, scr))

# His name is sahan.He is 22 years old, and his score is 88.550
print("His name is {}. He is {} years old, and his score is {}" .format(nm, ag, scr))

# His name is sahan.He is 22 years old, and his score is 88.550
print("His name is {1}. He is {0} years old, and his score is {2}" .format(ag, nm, scr))

# His name is sahan.He is 22 years old, and his score is 88.550
print("His name is {nm}. He is {ag} years old, and his score is {scr}" )
print(f"His name is {nm}. He is {ag} years old, and his score is {scr}" )