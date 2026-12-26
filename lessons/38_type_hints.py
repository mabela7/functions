# Lesson 38: Type hints
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def calculate_area(width: float, height: float) -> float:
    # : float suggests parameter types; -> float suggests return type.
    # Type hints document intent but Python does not enforce them.
    return width * height

print(calculate_area(4.5, 2.0))

# Try adding type hints to a minutes_to_seconds() function.
