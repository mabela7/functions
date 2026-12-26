# Lesson 19: Passing a function as an argument
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def double(number):
    return number * 2

def apply_to_five(operation):  # operation receives a function.
    return operation(5)  # Call the received function with 5.

print(apply_to_five(double))  # Pass function name, without calling it.

# Try creating triple() and passing it instead.
