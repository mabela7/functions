# Lesson 31: Closures
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def make_multiplier(factor):
    # The outer function creates a function using factor.
    def multiply(number):
        return number * factor  # Inner function remembers factor.
    return multiply  # Return the function itself, not multiply().

times_three = make_multiplier(3)
print(times_three(7))

# Try creating times_five. Explain where factor is stored.
