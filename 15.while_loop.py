#print 6 time word hello
i=0
while(i<6):
    print("hello")
    i=i+1

#numbers between 1 to 10
j=1
while(j<11):
    print(j)
    j=j+1

#get 5 numbers from user input and get sum of that numbers,using user while loop
i=1
sum = 0
while(i<=5):
    number = input('enter number ' + str(i) + ' : ')
    i = i+1
    sum = sum+i
    
print('sum of your entered numbers : ' + str(sum))
