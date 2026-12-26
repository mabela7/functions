# Lesson 16: Reading a global variable
# Level: Intermediate
# Study every comment, predict the output, then run this file.

tax_rate = 0.15  # Global variable: created outside the function.

def add_tax(price):
    tax = price * tax_rate  # Functions can read global variables.
    return price + tax

print(add_tax(100))

# Try changing tax_rate to 0.20.
