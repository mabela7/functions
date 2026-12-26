# Lesson 05: Returning a value
# Level: Beginner
# Read the comments beside each line before running this file.

def add(a, b):
    # a and b receive the arguments supplied by the caller.
    result = a + b  # = assigns a value; + adds the two numbers.
    return result  # return sends the value back and ends this function call.

answer = add(4, 6)  # Store the returned value in answer.
print(answer)

# Try it: store add(20, 30) in another variable and print it.
