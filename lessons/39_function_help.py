# Lesson 39: Inspecting function documentation
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def repeat_text(text: str, times: int = 2) -> str:
    """Return text repeated a chosen number of times."""
    return text * times  # String * integer repeats the string.

print(repeat_text("ha", 3))
help(repeat_text)  # help() displays signature and docstring.

# Try calling help() on a function you write.
