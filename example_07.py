# Python Lesson 2: Variables, Data Types and Input
# Section: Example 7: The classic bug: forgetting to convert
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

price = input("Price of one item: ")
print("Two items cost:", price * 2, type(price))
price = int(input("Price of one item: "))
print("Two items cost:", price * 2, type(price))
