# Python Lesson 3: Decisions with if, elif and else
# Section: Example 11: Account type by age
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

age = 60
if 0 <= age < 18:
    print("Minor account")
elif 18 <= age < 60:
    print("Regular savings account")
elif 60 <= age <= 120:
    print("Senior citizen account")
else:
    print("Please check the age entered")
print(18 <= 17 < 60, 0 <= 130 <= 120)
