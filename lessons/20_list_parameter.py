# Lesson 20: Passing a list into a function
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def average(numbers):
    if len(numbers) == 0:  # len() counts items; avoid division by zero.
        return None  # None means no result.
    return sum(numbers) / len(numbers)  # sum() adds list values.

print(average([4, 6, 8, 10]))

# Try an empty list and a list of your own.
