# Python Lesson 2: Variables, Data Types and Input
# Section: Example 11: Seeing float error, and rounding it away
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

a = 0.1 + 0.2
print(a, a == 0.3)
print(round(a, 2), round(a, 2) == 0.3, f"{a:.2f}")
print(round(1234.5678), round(2.5), round(3.5))
print(round(2.675, 2))
