# Lesson 48: Partial functions
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 48_partial_function.py

from functools import partial  # Import partial().

def multiply(a, b):
    return a * b

double_number = partial(multiply, 2)  # Fix first argument a=2.
print(double_number(9))  # Same as multiply(2, 9).

# Try creating triple_number by fixing a=3.
