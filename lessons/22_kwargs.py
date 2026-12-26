# Lesson 22: Using **kwargs
# Level: Upper intermediate
# Read each comment and understand the symbol before running.

def show_details(**details):
    # **details collects keyword arguments into a dictionary.
    for key, value in details.items():  # items() gives key-value pairs.
        print(key, "=", value)

show_details(name="Oz", age=17, city="Addis Ababa")

# Try adding country="Ethiopia".
