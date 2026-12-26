# Lesson 17: Writing a docstring
# Level: Intermediate
# Study every comment, predict the output, then run this file.

def celsius_to_fahrenheit(celsius):
    """Convert Celsius temperature to Fahrenheit."""  # Documentation string.
    return (celsius * 9 / 5) + 32

print(celsius_to_fahrenheit(25))
print(celsius_to_fahrenheit.__doc__)  # __doc__ stores the docstring.

# Try writing a docstring for a minutes-to-seconds function.
