# Lesson 47: Memoization with a cache
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 47_memoization.py

from functools import lru_cache  # Import a standard-library decorator.

@lru_cache(maxsize=None)  # Remember results so repeated calls can be faster.
def fibonacci(number):
    if number < 2:  # Base cases: fib(0)=0 and fib(1)=1.
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(30))
print(fibonacci.cache_info())  # Display cache statistics.

# Try calling fibonacci(30) again and inspect cache_info().
