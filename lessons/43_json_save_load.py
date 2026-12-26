# Lesson 43: Saving and loading JSON
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 43_json_save_load.py

import json  # Built-in module for converting Python data to/from JSON.

def save_user(filename, user):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(user, file, indent=4)  # Save dictionary as readable JSON.

def load_user(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)  # Load JSON text into Python data.

save_user("user.json", {"name": "Oz", "age": 17})
print(load_user("user.json"))

# Try adding a country field to the dictionary.
