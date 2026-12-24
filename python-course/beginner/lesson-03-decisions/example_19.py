# Python Lesson 3: Decisions with if, elif and else
# Section: Example 16: Validate marks safely
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

text = input("Enter marks (0 to 100): ").strip()
if not text.isdigit():
    print("Please type digits only, for example 72")
else:
    marks = int(text)
    if marks > 100:
        print("Marks cannot be more than 100")
    else:
        print("Marks accepted:", marks)
