# Lesson 24: Unpacking a dictionary with **
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def introduce(name, age):
    print(name, "is", age)

person = {"name": "Oz", "age": 17}  # Dictionary stores key:value pairs.
introduce(**person)  # ** spreads dictionary entries into keyword arguments.

# Try adding a city key and matching parameter.
