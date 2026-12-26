# Lesson 15: Local variable scope
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def calculate():
    score = 10  # Local variable: it exists inside this function.
    return score  # Return it so outside code can receive the value.

result = calculate()
print(result)

# Try printing score outside the function. Read the error, then remove that line.
