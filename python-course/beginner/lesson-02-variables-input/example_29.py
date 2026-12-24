# Python Lesson 2: Variables, Data Types and Input
# Section: Solution 8
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

amount = 3880
fives = amount // 500
amount = amount % 500
twos = amount // 200
amount = amount % 200
hundreds = amount // 100
left = amount % 100
print(f"500 x {fives}, 200 x {twos}, 100 x {hundreds}, left Rs {left}")
