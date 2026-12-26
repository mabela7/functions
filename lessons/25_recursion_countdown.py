# Lesson 25: Recursion: countdown
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def countdown(number):
    # Recursion means a function calls itself.
    if number <= 0:  # Base case tells recursive calls when to stop.
        print("Done!")
        return
    print(number)
    countdown(number - 1)  # Recursive call with smaller input.

countdown(5)

# Try changing the starting number. Trace each call.
