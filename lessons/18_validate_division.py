# Lesson 18: Validating function arguments
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def divide(a, b):
    if b == 0:  # == compares; check before dividing.
        return "Cannot divide by zero"
    return a / b  # / performs division.

print(divide(10, 2))
print(divide(10, 0))

# Try rejecting negative divisors too.
