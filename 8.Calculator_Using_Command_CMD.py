"""Simple command-line calculator.

Usage (Windows CMD):
    python Calculator_Using_Command_CMD.py -n1 10 -n2 5 -o +
    python Calculator_Using_Command_CMD.py --num1 12.5 --num2 2 --operator /

Options:
    -n1, --num1      First number (float)
    -n2, --num2      Second number (float)
    -o,  --operator  Math operator: +, -, *, / (default +)
"""

from argparse import ArgumentParser

# Create a parser object to read command-line arguments
parser = ArgumentParser()

# Define the three command-line arguments
# Note: type=float converts the input text into numbers
parser.add_argument('-n1','--num1', type = float)
parser.add_argument('-n2','--num2', type = float)
parser.add_argument('-o','--operator', choices= ['+','-','*','/'], default = '+')

# Read (parse) the arguments from the command line
args = parser.parse_args()

# Show the values that were provided (for clarity)
print(args.num1)
print(args.num2)
print(args.operator)

# Store parsed values in shorter variable names
num1 = args.num1
num2 = args.num2
operator = args.operator

# Perform the calculation based on the selected operator
if(operator == '+'):
    print(num1 + num2)
elif(operator == "-"):
    print(num1 - num2)
elif(operator == "/"):
    print(num1 / num2)
elif(operator == "*"):
    print(num1 * num2)
