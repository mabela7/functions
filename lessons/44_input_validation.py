# Lesson 44: Reusable input validation
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 44_input_validation.py

def require_positive(number):
    if number <= 0:  # <= means less than or equal to.
        raise ValueError("number must be positive")  # Raise an error.
    return number  # Return the value if valid.

try:
    print(require_positive(8))
    print(require_positive(-2))
except ValueError as error:  # error stores the exception details.
    print("Invalid:", error)

# Try validating zero and a positive decimal.
