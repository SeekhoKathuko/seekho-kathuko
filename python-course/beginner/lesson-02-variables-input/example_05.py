# Python Lesson 2: Variables, Data Types and Input
# Section: Example 5: A discount bug caused by precedence
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

price = 1200
wrong_total = price - 200 * 0.9
right_total = (price - 200) * 0.9
print("Wrong:", wrong_total, "| Right:", right_total)
print(2 + 3 * 4, (2 + 3) * 4)
print(2 ** 3 ** 2, -2 ** 2, (-2) ** 2)
