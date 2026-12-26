# Lesson 36: Callbacks
# Level: Advanced
# Read the explanation comments carefully; these ideas build on earlier lessons.

def finish_task():
    print("Task finished")

def run_task(callback):  # callback receives a function.
    print("Working...")
    callback()  # Call the supplied function at this point.

run_task(finish_task)  # Pass function itself, not finish_task().

# Try passing a different callback function.
