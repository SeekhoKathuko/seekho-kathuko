# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 3. Yes or no
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

answer = input("Print receipt? (yes/no): ").strip().lower()
if answer in ("yes", "y"):
    print("Printing receipt")
elif answer in ("no", "n"):
    print("No receipt")
else:
    print("Please answer yes or no")
