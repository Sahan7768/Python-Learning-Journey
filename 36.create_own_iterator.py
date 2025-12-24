#create a itaretor for even number genarate

class even:
    def __init__(self):
        self.y=2
    def __iter__(self):
        return self
    def __next__(self):
        val = self.y
        self.y+=2
        return val

myItr = even()
itr = iter(myItr)
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))
print(next(itr))