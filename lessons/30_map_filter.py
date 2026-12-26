# Lesson 30: Using map() and filter()
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def double(number):
    return number * 2

def is_even(number):
    return number % 2 == 0  # True for even, False for odd.

values = [1, 2, 3, 4, 5, 6]
doubled = list(map(double, values))  # map applies a function to every item.
evens = list(filter(is_even, values))  # filter keeps items returning True.
print(doubled)
print(evens)

# Try writing is_positive() and using it with filter().
