# Lesson 46: Composing functions
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 46_compose_functions.py

def add_one(number):
    return number + 1

def double(number):
    return number * 2

def compose(value, first, second):
    # first and second are functions passed as arguments.
    return second(first(value))  # Run first, then pass its result to second.

print(compose(4, add_one, double))  # double(add_one(4)) gives 10.

# Try reversing the order of first and second.
