# Lesson 06: print versus return
# Level: Beginner
# Read the comments beside each line before running this file.

def show_sum(a, b):
    print(a + b)  # print displays a value; it does not return that value.

def give_sum(a, b):
    return a + b  # return sends a value back to the caller.

shown = show_sum(2, 3)  # shown becomes None because there is no return.
given = give_sum(2, 3)  # given becomes 5.
print("shown:", shown)
print("given:", given)

# Try it: explain why the two variables contain different values.
