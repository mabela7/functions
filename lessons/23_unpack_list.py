# Lesson 23: Unpacking a list with *
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def add_three(a, b, c):
    return a + b + c

values = [2, 3, 4]  # A list of three values.
print(add_three(*values))  # * spreads list items into positional arguments.

# Try a list with only two items. Read the error.
