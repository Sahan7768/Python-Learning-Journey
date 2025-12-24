#continue statement
for i in range(1,6):
    if(i == 4):
        print('skip the number : ' + str(i))
        continue
    print(i)

print('----------------------------------')
i = 0
while(i<5):
    i+=1
    if(i == 3):
        print('skip the number : ' + str(i))
        continue
    print(i)

#break statement
for i in range(1,6):
    if(i == 4):
        print('break(stop) the loop when i==4  ')
        break
    print(i)

print('----------------------------------')
i = 0
while(i<5):
    i+=1
    if(i == 3):
        print('break(stop) the loop when i==3  ')
        break
    print(i)