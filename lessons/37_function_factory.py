# Lesson 37: Function factories
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def create_power(exponent):
    def power(base):
        return base ** exponent  # Inner function remembers exponent.
    return power  # Return configured function.

cube = create_power(3)
print(cube(4))

# Try creating a function that raises numbers to power 4.
