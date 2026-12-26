# Lesson 29: Using a function as a sorting key
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def by_length(word):
    return len(word)  # Return length; sorted() uses it to compare words.

words = ["python", "cat", "function", "AI"]
print(sorted(words, key=by_length))  # key= accepts a function itself.

# Try reverse=True to sort longest to shortest.
