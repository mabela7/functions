# Lesson 42: Reading from a file
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 42_file_reader.py

def read_note(filename):
    with open(filename, "r", encoding="utf-8") as file:
        # r means read-only; file is the opened file object.
        content = file.read()  # read() returns the file's text.
    return content  # Return text after the file is closed.

# Run lesson 41 first to create my_note.txt.
print(read_note("my_note.txt"))

# Try reading a second text file you create.
