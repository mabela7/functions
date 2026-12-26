"""
FUNCTIONS COURSE RUNNER
Run this file to choose ONE lesson and execute only that lesson.

Run from the repository folder:
    python run.py
"""

from pathlib import Path  # Path helps us work with folders and file paths.
import subprocess          # subprocess lets this program start another Python file.
import sys                 # sys gives us the Python interpreter currently running this file.


def get_lessons():
    """Find all Python lesson files inside the lessons folder."""

    # __file__ means the location of this runner.py file.
    # .parent means the folder containing this file.
    # / "lessons" means the lessons folder inside that folder.
    lessons_folder = Path(__file__).parent / "lessons"

    # glob("*.py") finds files ending in .py.
    # sorted(...) puts them in filename order: 01, 02, 03, ...
    lesson_files = sorted(lessons_folder.glob("*.py"))

    return lesson_files  # Give the list of lesson file paths back to the caller.


def show_lessons(lesson_files):
    """Print a numbered menu of the available lessons."""

    print("\n=== PYTHON FUNCTIONS COURSE ===")

    # enumerate(..., start=1) gives each lesson a number beginning at 1.
    for number, lesson_path in enumerate(lesson_files, start=1):
        # .stem is the filename without the .py ending.
        print(f"{number:2}. {lesson_path.stem}")

    print(" 0. Exit")


def run_lesson(lesson_files, choice):
    """Run exactly one lesson selected by its menu number."""

    # Menu numbers begin at 1, but Python list positions begin at 0.
    selected_lesson = lesson_files[choice - 1]

    print(f"\nRunning: {selected_lesson.name}")
    print("-" * 45)

    # sys.executable is the same Python interpreter running this runner.
    # check=False lets the runner return to the menu even if a lesson has an error.
    subprocess.run([sys.executable, str(selected_lesson)], check=False)

    print("\n" + "-" * 45)
    print("Lesson finished. You can choose another lesson.")


def main():
    """Control the menu and keep asking until the user exits."""

    lesson_files = get_lessons()

    # If no lesson files were found, show an explanation and stop.
    if not lesson_files:
        print("No lessons found. Make sure the lessons folder is beside run.py.")
        return

    while True:  # Repeat the menu until the user chooses 0.
        show_lessons(lesson_files)

        # input(...) displays a prompt and waits for the user's keyboard input.
        choice_text = input("\nChoose a lesson number: ").strip()

        # isdigit() checks whether the input contains only digits.
        if not choice_text.isdigit():
            print("Enter a number from 0 to", len(lesson_files) + 0)
            continue  # Go back to the top of the loop and show the menu again.

        choice = int(choice_text)  # Convert the text, such as "3", into integer 3.

        if choice == 0:
            print("Exiting the course runner.")
            break  # Stop the while loop.

        if choice < 1 or choice > len(lesson_files):
            print("That lesson number does not exist.")
            continue

        run_lesson(lesson_files, choice)


# This condition is True only when you run this file directly.
# It prevents main() from starting automatically if this file is imported.
if __name__ == "__main__":
    main()
