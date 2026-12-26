# Lesson 33: Decorator with arguments
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def announce(function):
    def wrapper(*args, **kwargs):  # Capture any positional/keyword arguments.
        print("Calling", function.__name__)
        result = function(*args, **kwargs)  # Forward them to original function.
        print("Finished")
        return result  # Preserve original return value.
    return wrapper

@announce
def add(a, b):
    return a + b

print(add(3, 4))

# Try decorating a function with three parameters.
