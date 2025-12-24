# Operators

# Arithmetic Operators
# Arithmetic operators are used to perform mathematical operations like addition, subtraction, multiplication, and division.
# / , * , +, -, %, //, **, and @

a = 10
b = 20
c = 30

# Addition
addition = a + b
print("Addition:", addition)  # Output: 30

# Subtraction
subtraction = b - a
print("Subtraction:", subtraction)  # Output: 10

# Multiplication
multiplication = a * b
print("Multiplication:", multiplication)  # Output: 200

# Division
division = b / a
print("Division:", division)  # Output: 2.0

# Modulus
modulus = b % a
print("Modulus:", modulus)  # Output: 0

# Floor Division
floor_division = b // a
print("Floor Division:", floor_division)  # Output: 2

# Exponentiation
exponentiation = a ** 2
print("Exponentiation:", exponentiation)  # Output: 100

# Matrix Multiplication
matrix_a = [[1, 2], [3, 4]]
matrix_b = [[5, 6], [7, 8]]
matrix_multiplication = [[0, 0], [0, 0]]
for i in range(len(matrix_a)):
    for j in range(len(matrix_b[0])):
        for k in range(len(matrix_b)):
            matrix_multiplication[i][j] += matrix_a[i][k] * matrix_b[k][j]
print("Matrix Multiplication:", matrix_multiplication)  # Output: [[19, 22], [43, 50]]


# Comparison Operators
# Comparison operators are used to compare two values and return a boolean result (True or False).
# == , != , >, <, >=, <=

x = 10
y = 20

# Equal to
equal_to = x == y
print("Equal to:", equal_to)  # Output: False

# Not equal to
not_equal_to = x != y
print("Not equal to:", not_equal_to)  # Output: True

# Greater than
greater_than = x > y
print("Greater than:", greater_than)  # Output: False

# Less than
less_than = x < y
print("Less than:", less_than)  # Output: True

# Greater than or equal to
greater_than_or_equal_to = x >= y
print("Greater than or equal to:", greater_than_or_equal_to)  # Output: False

# Less than or equal to
less_than_or_equal_to = x <= y
print("Less than or equal to:", less_than_or_equal_to)  # Output: True


# Logical Operators
# Logical operators are used to combine conditional statements.
# and , or , not


a = True
b = False


# Logical AND
logical_and = a and b
print("Logical AND:", logical_and)  # Output: False

# Logical OR
logical_or = a or b
print("Logical OR:", logical_or)  # Output: True

# Logical NOT
logical_not = not a
print("Logical NOT:", logical_not)  # Output: False


# Assignment Operators
# Assignment operators are used to assign values to variables.
# = , += , -= , *= , /= , %= , //= , **= , @=


a = 10
b = 20

# Assignment
a = b
print("Assignment:", a)  # Output: 20

# Add and assign
a += b
print("Add and assign:", a)  # Output: 40

# Subtract and assign
a -= b
print("Subtract and assign:", a)  # Output: 20

# Multiply and assign
a *= b
print("Multiply and assign:", a)  # Output: 400

# Divide and assign
a /= b
print("Divide and assign:", a)  # Output: 20.0

# Modulus and assign
a %= b
print("Modulus and assign:", a)  # Output: 0.0

# Floor divide and assign
a //= b
print("Floor divide and assign:", a)  # Output: 0.0

# Exponentiate and assign
a **= b
print("Exponentiate and assign:", a)  # Output: 0.0

# Matrix multiply and assign
matrix_a = [[1, 2], [3, 4]]
matrix_b = [[5, 6], [7, 8]]
matrix_multiplication = [[0, 0], [0, 0]]
for i in range(len(matrix_a)):
    for j in range(len(matrix_b[0])):
        for k in range(len(matrix_b)):
            matrix_multiplication[i][j] += matrix_a[i][k] * matrix_b[k][j]
print("Matrix Multiply and assign:", matrix_multiplication)  # Output: [[19, 22], [43, 50]]


# Identity Operators
# Identity operators are used to compare the memory locations of two objects.
# is , is not


a = [1, 2, 3]
b = [1, 2, 3]


# Identity operator
identity_operator = a is b
print("Identity operator:", identity_operator)  # Output: False

# Identity operator not
identity_operator_not = a is not b
print("Identity operator not:", identity_operator_not)  # Output: True

# Membership Operators
# Membership operators are used to test if a value is a member of a sequence (like a list, tuple, or string).
# in , not in
a = [1, 2, 3, 4, 5]

# Membership operator
membership_operator = 3 in a
print("Membership operator:", membership_operator)  # Output: True

# Membership operator not
membership_operator_not = 6 not in a
print("Membership operator not:", membership_operator_not)  # Output: True


# Bitwise Operators
# Bitwise operators are used to perform bit-level operations on integers.
# & , | , ^, ~, <<, >>


a = 10  # 1010 in binary
b = 4   # 0100 in binary

# Bitwise AND
bitwise_and = a & b
print("Bitwise AND:", bitwise_and)  # Output: 0

# Bitwise OR
bitwise_or = a | b
print("Bitwise OR:", bitwise_or)  # Output: 14

# Bitwise XOR
bitwise_xor = a ^ b
print("Bitwise XOR:", bitwise_xor)  # Output: 14

# Bitwise NOT
bitwise_not = ~a
print("Bitwise NOT:", bitwise_not)  # Output: -11

# Bitwise left shift
bitwise_left_shift = a << 1
print("Bitwise left shift:", bitwise_left_shift)  # Output: 20

# Bitwise right shift
bitwise_right_shift = a >> 1
print("Bitwise right shift:", bitwise_right_shift)  # Output: 5


# Ternary Operator
# The ternary operator is a shorthand way to write an if-else statement.


a = 10
b = 20

# Ternary operator
ternary_operator = a if a > b else b
print("Ternary operator:", ternary_operator)  # Output: 20


# Conditional Operator
# The conditional operator is used to evaluate a condition and return one of two values based on the result.

a = 10
b = 20
# Conditional operator
conditional_operator = a if a > b else b
print("Conditional operator:", conditional_operator)  # Output: 20

# Null Coalescing Operator
# The null coalescing operator is used to return the first non-null value from a list of values.

a = None
b = 20
c = 30

# Null coalescing operator
null_coalescing_operator = a if a is not None else b if b is not None else c
print("Null coalescing operator:", null_coalescing_operator)  # Output: 20


# Chained Operators
# Chained operators are used to perform multiple operations in a single line.

a = 10
b = 20
c = 30

# Chained operators
chained_operators = a + b - c
print("Chained operators:", chained_operators)  # Output: 0

# Chained operators with comparison
chained_comparison = a < b < c
print("Chained comparison:", chained_comparison)  # Output: True

# Chained operators with logical
chained_logical = a < b and b < c
print("Chained logical:", chained_logical)  # Output: True

# Chained operators with assignment
a = b = c = 10
print("Chained assignment:", a, b, c)  # Output: 10 10 10

# Chained operators with identity
a = [1, 2, 3]
b = [1, 2, 3]
# Chained identity operators
chained_identity = a is b is not None
print("Chained identity operators:", chained_identity)  # Output: False

# Chained operators with membership
a = [1, 2, 3]
b = 2
# Chained membership operators
chained_membership = b in a
print("Chained membership operators:", chained_membership)  # Output: True

# Chained operators with bitwise
a = 10  # 1010 in binary
b = 4   # 0100 in binary
# Chained bitwise operators
chained_bitwise = a & b | a ^ b
print("Chained bitwise operators:", chained_bitwise)  # Output: 14

# Chained operators with arithmetic
a = 10
b = 20
c = 30
# Chained arithmetic operators
chained_arithmetic = a + b * c - a / b
print("Chained arithmetic operators:", chained_arithmetic)  # Output: 590.0

# Chained operators with conditional
a = 10
b = 20
c = 30
# Chained conditional operators
chained_conditional = a if a > b else b if b > c else c
print("Chained conditional operators:", chained_conditional)  # Output: 30

# Chained operators with null coalescing
a = None
b = 20
c = 30
# Chained null coalescing operators
chained_null_coalescing = a if a is not None else b if b is not None else c
print("Chained null coalescing operators:", chained_null_coalescing)  # Output: 20















