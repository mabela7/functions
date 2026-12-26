# Lesson 40: Handling errors in a function
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def safe_integer(value):
    try:  # Start code that might raise an error.
        return int(value)  # int() converts valid numeric text to an integer.
    except ValueError:  # Runs if conversion fails with ValueError.
        return None  # None means no valid integer was produced.

print(safe_integer("42"))
print(safe_integer("hello"))

# Try empty text and decimal text such as "3.5".
