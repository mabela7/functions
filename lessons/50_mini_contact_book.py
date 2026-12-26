# Lesson 50: Mini contact book with functions
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 50_mini_contact_book.py

contacts = {}  # Dictionary: names are keys, phone numbers are values.

def add_contact(book, name, phone):
    book[name] = phone  # Add or replace a key-value pair.

def find_contact(book, name):
    return book.get(name, "Contact not found")  # get() provides a fallback.

def show_contacts(book):
    for name, phone in book.items():  # Loop through key-value pairs.
        print(name, "-", phone)

add_contact(contacts, "Mabela", "0911000000")
add_contact(contacts, "Oz", "0922000000")
print(find_contact(contacts, "Oz"))
show_contacts(contacts)

# Try writing remove_contact(book, name) and test it.
