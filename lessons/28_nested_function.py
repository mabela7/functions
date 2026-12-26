# Lesson 28: Nested functions
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def make_message(name):  # Outer function.
    def format_name():  # Inner function is defined inside the outer one.
        return name.upper()  # Inner function can read outer variable name.
    return "Hello, " + format_name()

print(make_message("oz"))

# Try changing upper() to lower() or title().
