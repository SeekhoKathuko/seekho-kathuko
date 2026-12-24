# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 1. Voting check
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

age = int(input("Age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not yet.", 18 - age, "years to go")
