# Python Lesson 3: Decisions with if, elif and else
# Section: Example 15: Labels in one line
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

marks = 38
result = "PASS" if marks >= 40 else "FAIL"
items = 1
print(f"Result: {result}")
print(f"You have {items} {'item' if items == 1 else 'items'} in your cart")
