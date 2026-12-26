# Lesson 07: Joining strings in a function
# Level: Beginner
# Read the comments beside each line before running this file.

def make_greeting(name):
    # name is expected to contain text (a string).
    message = "Welcome, " + name + "!"  # + joins strings together.
    return message

print(make_greeting("Oz"))

# Try it: add a second parameter called city and include it in the message.
