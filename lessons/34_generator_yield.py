# Lesson 34: Generator functions and yield
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number  # Pause and provide one value to the caller.
        number += 1  # Continue from here when next value is requested.

for value in count_up_to(3):
    print(value)

# Try making a generator that counts down.
