# Lesson 21: Using *args
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def add_all(*numbers):
    # *numbers collects extra positional arguments into a tuple.
    total = 0
    for number in numbers:  # Visit every supplied value.
        total += number  # Same as total = total + number.
    return total

print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))

# Try calling add_all() with zero, one, and many arguments.
