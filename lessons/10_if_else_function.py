# Lesson 10: A function with if and else
# Level: Beginner
# Read the comments beside each line before running this file.

def even_or_odd(number):
    # % calculates the remainder after division.
    if number % 2 == 0:  # == checks whether the remainder equals zero.
        return "even"
    else:  # else runs when the if condition is False.
        return "odd"

print(even_or_odd(8))
print(even_or_odd(7))

# Try it: make a function that returns "positive", "negative", or "zero".
