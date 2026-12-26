# LEVEL 3 — UPPER INTERMEDIATE: functions 21–30.
# 21: *args collects any count of positional arguments into a tuple.
def add_all(*numbers):
    total = 0
    for number in numbers:  # Visit each collected value.
        total += number  # Same as total = total + number.
    return total
print(add_all(1, 2, 3), add_all(10, 20, 30, 40))
# 22: **kwargs collects keyword arguments into a dictionary.
def show_details(**details):
    for key, value in details.items():  # items() gives key-value pairs.
        print(key, "=", value)
show_details(name="Oz", age=17, city="Addis Ababa")
# 23: * unpacks a list into positional arguments.
def add_three(a, b, c):
    return a + b + c
values = [2, 3, 4]
print(add_three(*values))
# 24: ** unpacks dictionary entries into keyword arguments.
def introduce(name, age):
    print(name, "is", age)
person = {"name": "Oz", "age": 17}  # Dictionary uses key:value.
introduce(**person)
# 25: recursion; function calls itself.
def countdown(number):
    if number <= 0:  # Base case tells recursion to stop.
        print("Done!")
        return
    print(number)
    countdown(number - 1)  # Recursive call with smaller input.
countdown(5)
# 26: recursive factorial.
def factorial(number):
    if number < 0:
        raise ValueError("number cannot be negative")  # Raise an error.
    if number <= 1:  # Base cases: 0! and 1! equal 1.
        return 1
    return number * factorial(number - 1)
print(factorial(5))
# 27: lambda creates a small anonymous function.
square = lambda number: number ** 2  # parameter: expression returned.
print(square(6))
# 28: nested function.
def make_message(name):  # Outer function.
    def format_name():  # Inner function.
        return name.upper()  # Inner function can read outer variable.
    return "Hello, " + format_name()
print(make_message("oz"))
# 29: function used as a sorting key.
def by_length(word):
    return len(word)  # Length determines sorting order.
words = ["python", "cat", "function", "AI"]
print(sorted(words, key=by_length))  # key receives a function.
# 30: map transforms; filter selects.
def double(number):
    return number * 2
def is_even(number):
    return number % 2 == 0  # True for even, False for odd.
values = [1, 2, 3, 4, 5, 6]
print(list(map(double, values)))
print(list(filter(is_even, values)))
# CHALLENGE: Write recursive sum_list() that returns the sum of a list.
