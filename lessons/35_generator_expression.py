# Lesson 35: Generator expressions
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

squares = (number * number for number in range(1, 5))
# Parentheses create a generator expression; values are produced when needed.
# range(1, 5) gives 1, 2, 3, 4.
for square in squares:
    print(square)

# Try generating cubes instead of squares.
