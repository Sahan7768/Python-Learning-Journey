# data types with examples
# # In Python, there are several built-in data types that can be used to store different types of data.

# # The most common data types are:

# # 1. int: Integer data type, used to store whole numbers.

a = 10
b = 20
c = a + b
print(c)  # Output: 30
print(type(a))  # Output: <class 'int'>
print(a.__sizeof__())  # Output: 28

# # 2. float: Floating-point data type, used to store decimal numbers.

c = 10.5
d = 20.5
e = c + d
print(e)  # Output: 31.0
print(type(c))  # Output: <class 'float'>
print(c.__sizeof__())  # Output: 24

# # 3. str: String data type, used to store text.

f = "Hello, World!"
print(f)  # Output: Hello, World!
print(type(f))  # Output: <class 'str'>
print(f.__sizeof__())  # Output: 62

# # 4. bool: Boolean data type, used to store True or False values.

g = True
print(g)  # Output: True
print(type(g))  # Output: <class 'bool'>

# # 5. list: List data type, used to store a collection of items.

h = [1, 2, 3, 4, 5]
print(h)  # Output: [1, 2, 3, 4, 5]
print(type(h))  # Output: <class 'list'>
print(h.__sizeof__())  # Output: 96

# # 6. tuple: Tuple data type, used to store a collection of items that cannot be changed.

i = (1, 2, 3, 4, 5)
print(i)  # Output: (1, 2, 3, 4, 5)
print(type(i))  # Output: <class 'tuple'>
print(i.__sizeof__())  # Output: 56

# # 7. set: Set data type, used to store a collection of unique items.

j = {1, 2, 3, 4, 5}
print(j)  # Output: {1, 2, 3, 4, 5}
print(type(j))  # Output: <class 'set'>
print(j.__sizeof__())  # Output: 216

# # 8. dict: Dictionary data type, used to store a collection of key-value pairs.

k = {"name": "Sahan", "age": 20, "weight": 76}
print(k)  # Output: {'name': 'Sahan', 'age': 20, 'weight': 76}
print(type(k))  # Output: <class 'dict'>
print(k.__sizeof__())  # Output: 240
# # 9. None: None data type, used to represent the absence of a value.

l = None
print(l)  # Output: None
print(type(l))  # Output: <class 'NoneType'>
print(l.__sizeof__())  # Output: 16

# # 10. complex: Complex data type, used to store complex numbers.

m = 1 + 2j
o = complex(1, 2)
print(o)  # Output: (1+2j)
print(type(o))  # Output: <class 'complex'>
print(m)  # Output: (1+2j)
print(type(m))  # Output: <class 'complex'>
print(m.__sizeof__())  # Output: 32

# # 11. bytes: Bytes data type, used to store binary data.

n = b"Hello, World!"
print(n)  # Output: b'Hello, World!'
print(type(n))  # Output: <class 'bytes'>
print(n.__sizeof__())  # Output: 62




