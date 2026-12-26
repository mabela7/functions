# Lesson 45: Recursive search in a list
# Level: Practical / Expert
# This is one independent file. Run it by itself with: python 45_recursive_search.py

def contains(items, target):
    if not items:  # Base case: no items remain.
        return False
    if items[0] == target:  # [0] accesses the first item.
        return True
    return contains(items[1:], target)  # [1:] is a slice without first item.

print(contains([3, 8, 2, 9], 2))
print(contains([3, 8, 2, 9], 7))

# Try searching for another number.
