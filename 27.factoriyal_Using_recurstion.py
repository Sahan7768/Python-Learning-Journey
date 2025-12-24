

def recursion_fact(n):
    if(n == 1):
        return 1
    else:
        return n * recursion_fact(n-1)

print(recursion_fact(5))