# LEVEL 4 — ADVANCED: functions 31–40.
# 31: closure; inner function remembers outer variable.
def make_multiplier(factor):
    def multiply(number):
        return number * factor  # factor is remembered after outer call.
    return multiply  # Return function itself, not multiply().
times_three = make_multiplier(3)
print(times_three(7))
# 32: decorator wraps another function.
def announce(function):
    def wrapper():
        print("Starting...")
        function()  # Run original function.
        print("Finished.")
    return wrapper
@announce  # Equivalent to greet = announce(greet).
def greet():
    print("Hello!")
greet()
# 33: decorator forwards any arguments and preserves return value.
def announce_calls(function):
    def wrapper(*args, **kwargs):  # Collect incoming arguments.
        print("Calling", function.__name__)
        result = function(*args, **kwargs)  # Forward arguments.
        print("Finished")
        return result
    return wrapper
@announce_calls
def add(a, b):
    return a + b
print(add(3, 4))
# 34: generator; yield produces values one at a time.
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number  # Pause and provide a value.
        number += 1  # Continue when next value is requested.
for value in count_up_to(3):
    print(value)
# 35: generator expression; parentheses create lazy sequence.
squares = (number * number for number in range(1, 5))
for square in squares:
    print(square)
# 36: callback; pass a function to be called later.
def finish_task():
    print("Task finished")
def run_task(callback):
    print("Working...")
    callback()  # Call the supplied function.
run_task(finish_task)  # Pass function without ().
# 37: function factory.
def create_power(exponent):
    def power(base):
        return base ** exponent  # Inner function remembers exponent.
    return power
cube = create_power(3)
print(cube(4))
# 38: type hints; : and -> document intended types.
def calculate_area(width: float, height: float) -> float:
    return width * height  # Python does not enforce type hints.
print(calculate_area(4.5, 2.0))
# 39: inspect function documentation.
def repeat_text(text: str, times: int = 2) -> str:
    """Return text repeated a chosen number of times."""
    return text * times
print(repeat_text("ha", 3))
help(repeat_text)
# 40: handle conversion errors.
def safe_integer(value):
    try:  # Begin code that may fail.
        return int(value)
    except ValueError:  # Run if conversion raises ValueError.
        return None
print(safe_integer("42"), safe_integer("hello"))
# CHALLENGE: Write a decorator that prints before and after a function call.
