# Lesson 26: Recursive factorial
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def factorial(number):
    if number < 0:
        raise ValueError("number cannot be negative")
    if number <= 1:  # Base case: 0! and 1! both equal 1.
        return 1
    return number * factorial(number - 1)  # Recursive formula.

print(factorial(5))  # 120.

# Try factorial(6), then trace the calls on paper.
