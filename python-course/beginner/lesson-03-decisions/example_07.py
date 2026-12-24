# Python Lesson 3: Decisions with if, elif and else
# Section: Example 7: The order bug: a topper gets a C
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

marks = 95
if marks >= 40:
    grade = "C"
elif marks >= 60:
    grade = "B"
elif marks >= 90:
    grade = "A+"
else:
    grade = "F"
print("Marks:", marks, "Grade:", grade)
