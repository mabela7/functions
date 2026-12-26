# Lesson 11: Default parameter
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def greet(name="friend"):
    # name="friend" sets a default used when no argument is passed.
    print("Hello", name)

greet()  # Uses default.
greet("Oz")  # Overrides default.

# Try it: change the default and call both ways.
