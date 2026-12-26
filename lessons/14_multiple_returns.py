# Lesson 14: Returning multiple values
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def calculate(a, b):
    total = a + b
    difference = a - b
    return total, difference  # Comma groups values into a tuple.

sum_result, difference_result = calculate(9, 4)  # Unpack tuple values.
print(sum_result, difference_result)

# Try it: also return the product and unpack all three values.
