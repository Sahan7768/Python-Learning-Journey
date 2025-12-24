import random

#we can genarate random numbers using random() function
y = random.random()
print(y)

#we can genarate random number througth range.using uniform function
x = random.uniform(1,10)
print(x)

#we can genarate integer numbers using randint()
r = random.randint(0,10) #need to used the range of the genarate numb
print(r)

#select the random from list.used the choice() function
name = ['nimal','kamal','saman']
winner = random.choice(name)
print(winner)
#we need to two name or more name then we used choices() function
winners = random.choices(name, k=2) #we need to give the how many names choice the from list.it give the k=" "
print(winners)


numbers = list(range(1,10))
print(numbers) #it's give the continues then it shuffle like this
random.shuffle(numbers) #then used the shuffle() function for shuffle the numbers
print(numbers)
