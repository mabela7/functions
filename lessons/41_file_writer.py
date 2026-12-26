# Lesson 41: Writing to a file
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 41_file_writer.py

def save_note(filename, note):
    # filename is the path/name; note is the text to save.
    with open(filename, "w", encoding="utf-8") as file:
        # open() opens a file; w means write/replace; with closes it safely.
        file.write(note)  # write() sends text into the file.

save_note("my_note.txt", "Functions can save data!")
print("Saved my_note.txt")

# Try changing the note and filename.
