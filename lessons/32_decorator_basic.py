# Lesson 32: A basic decorator
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def announce(function):
    # A decorator receives another function.
    def wrapper():
        print("Starting...")
        function()  # Run the original function.
        print("Finished.")
    return wrapper  # Return the new wrapped function.

@announce  # Equivalent to greet = announce(greet).
def greet():
    print("Hello!")

greet()

# Try decorating a second function.
