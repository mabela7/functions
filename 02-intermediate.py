# LEVEL 2 — INTERMEDIATE: functions 11–20. Run: python 02-intermediate.py
# 11: default parameter; = supplies a fallback value.
def greet(name="friend"):
    print("Hello", name)
greet()
greet("Oz")
# 12: keyword arguments; name=value identifies the parameter.
def pet(name, animal):
    print(name, "is a", animal)
pet(animal="cat", name="Mimi")
# 13: positional + keyword arguments.
def profile(name, age, city):
    print(name, age, city)
profile("Oz", age=17, city="Addis Ababa")
# 14: return multiple values; comma groups them into a tuple.
def calculate(a, b):
    return a + b, a - b
total, difference = calculate(9, 4)  # Unpack returned tuple.
print(total, difference)
# 15: local scope; variable exists inside function.
def get_score():
    score = 10  # Local variable.
    return score
result = get_score()
print(result)
# 16: reading a global variable.
tax_rate = 0.15  # Global: created outside function.
def add_tax(price):
    tax = price * tax_rate  # Function can read global variable.
    return price + tax
print(add_tax(100))
# 17: docstring; text describing a function.
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32
print(celsius_to_fahrenheit(25))
print(celsius_to_fahrenheit.__doc__)  # __doc__ contains documentation.
# 18: validation before division.
def divide(a, b):
    if b == 0:  # == compares; prevents division by zero.
        return "Cannot divide by zero"
    return a / b  # / divides.
print(divide(10, 2), divide(10, 0))
# 19: function passed as an argument.
def double(number):
    return number * 2
def apply_to_five(operation):  # operation receives a function.
    return operation(5)  # Call the received function.
print(apply_to_five(double))  # Pass name without ().
# 20: list parameter.
def average(numbers):
    if len(numbers) == 0:  # len counts; avoid dividing by zero.
        return None  # None means no result.
    return sum(numbers) / len(numbers)  # sum adds list values.
print(average([4, 6, 8, 10]))
# CHALLENGE: Add a default city to profile(); test both calling styles.
