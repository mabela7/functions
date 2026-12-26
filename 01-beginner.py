# LEVEL 1 — BEGINNER: functions 01–10. Run: python 01-beginner.py
# 01: define and call
def greet():  # def starts a definition; greet is the function name; () has no parameters.
    print("Hello!")  # Indented lines belong to the function.
greet()  # Calling a function means writing its name followed by ().
# 02: reuse
def wave():
    print("Hi!")
wave()
wave()  # Same function can be called repeatedly.
# 03: parameter
def greet_person(name):  # name is a parameter (placeholder).
    print("Hello", name)
greet_person("Oz")  # "Oz" is an argument (actual value).
# 04: two parameters
def introduce(name, age):  # Comma separates parameters.
    print(name, "is", age)
introduce("Mabela", 17)  # Positional arguments match left-to-right.
# 05: return
def add(a, b):
    result = a + b  # = assigns; + adds.
    return result  # Sends value back and ends this call.
answer = add(4, 6)  # Store returned value.
print(answer)
# 06: print vs return
def show_sum(a, b):
    print(a + b)  # Displays value; does not return it.
def give_sum(a, b):
    return a + b  # Sends value to caller.
shown = show_sum(2, 3)  # shown is None: no return statement.
given = give_sum(2, 3)  # given is 5.
print(shown, given)
# 07: string function
def make_greeting(name):
    message = "Welcome, " + name + "!"  # + joins strings.
    return message
print(make_greeting("Oz"))
# 08: number function
def square(number):
    return number ** 2  # ** means exponentiation (power).
print(square(5))
# 09: input
def ask_name():
    name = input("Your name: ")  # input() reads typed text.
    return name
user_name = ask_name()
print("Hello", user_name)
# 10: condition
def even_or_odd(number):
    if number % 2 == 0:  # % remainder; == comparison.
        return "even"
    else:  # Runs if condition is False.
        return "odd"
print(even_or_odd(8), even_or_odd(7))
# SYMBOLS: def defines; () holds parameters/arguments; : starts a block;
# indentation groups code; # begins a comment; return sends a result.
# CHALLENGE: Change the arguments, predict output, then run again.
