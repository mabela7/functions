# LEVEL 5 — PRACTICAL / EXPERT: functions 41–50.
# Run: python 05-practical-expert.py. All examples run in order.
# 41: write to a file.
def save_note(filename, note):
    with open(filename, "w", encoding="utf-8") as file:  # w=write; with closes safely.
        file.write(note)  # Store text in the file.
save_note("my_note.txt", "Functions can save data!")
# 42: read a file created above.
def read_note(filename):
    with open(filename, "r", encoding="utf-8") as file:  # r=read.
        content = file.read()  # Read all text.
    return content
print(read_note("my_note.txt"))
# 43: save and load JSON.
import json  # Standard library module.
def save_user(filename, user):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(user, file, indent=4)  # Convert Python data to JSON text.
def load_user(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)  # Convert JSON text back to Python data.
save_user("user.json", {"name": "Oz", "age": 17})
print(load_user("user.json"))
# 44: validate data using exceptions.
def require_positive(number):
    if number <= 0:
        raise ValueError("number must be positive")
    return number
try:
    print(require_positive(8))
    print(require_positive(-2))
except ValueError as error:  # error stores exception details.
    print("Invalid:", error)
# 45: recursive search.
def contains(items, target):
    if not items:  # Empty list is the base case.
        return False
    if items[0] == target:  # [0] gets first item.
        return True
    return contains(items[1:], target)  # [1:] is a slice without first item.
print(contains([3, 8, 2, 9], 2))
# 46: compose functions (run one function's result through another).
def add_one(number):
    return number + 1
def double(number):
    return number * 2
def compose(value, first, second):
    return second(first(value))  # first runs before second.
print(compose(4, add_one, double))
# 47: memoization/cache.
from functools import lru_cache
@lru_cache(maxsize=None)  # Remember calculated results.
def fibonacci(number):
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)
print(fibonacci(30))
print(fibonacci.cache_info())  # Show cache statistics.
# 48: partial pre-fills one argument.
from functools import partial
def multiply(a, b):
    return a * b
double_number = partial(multiply, 2)  # Fix a=2.
print(double_number(9))  # Same as multiply(2, 9).
# 49: calculator; dictionary maps symbols to functions.
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
operations = {"+": add, "-": subtract, "*": multiply}
choice = input("Choose +, -, or *: ")
first = float(input("First number: "))  # float converts text to decimal.
second = float(input("Second number: "))
if choice in operations:
    print("Result:", operations[choice](first, second))  # Look up and call.
else:
    print("Unknown operation")
# 50: mini contact book.
contacts = {}  # Dictionary stores name -> phone number.
def add_contact(book, name, phone):
    book[name] = phone  # Add or replace entry.
def find_contact(book, name):
    return book.get(name, "Contact not found")  # get() provides fallback.
def show_contacts(book):
    for name, phone in book.items():
        print(name, "-", phone)
add_contact(contacts, "Mabela", "0911000000")
add_contact(contacts, "Oz", "0922000000")
print(find_contact(contacts, "Oz"))
show_contacts(contacts)
# SYMBOLS: with manages files; {} creates dictionaries; [] indexes/slices;
# @ applies decorator; try/except catches errors; -> marks return type.
# CHALLENGE: Add remove_contact(book, name), then test it.
