# Lesson 09: Using input inside a function
# Level: Beginner
# Read the comments beside each line before running this file.

def ask_name():
    # This function asks the user for text.
    name = input("Enter your name: ")  # input() returns the typed text.
    return name  # Send the text back to the code that called the function.

user_name = ask_name()  # Store the returned text.
print("Hello", user_name)

# Try it: make an ask_age() function. Remember input() returns text.
