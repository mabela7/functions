# Lesson 49: Mini calculator using functions
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 49_mini_calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

operations = {"+": add, "-": subtract, "*": multiply}  # Map symbols to functions.
choice = input("Choose +, -, or *: ")
first = float(input("First number: "))  # float() converts text to a decimal.
second = float(input("Second number: "))
if choice in operations:  # Check if symbol is a dictionary key.
    print("Result:", operations[choice](first, second))  # Look up and call it.
else:
    print("Unknown operation")

# Try adding a divide() function and handling division by zero.
