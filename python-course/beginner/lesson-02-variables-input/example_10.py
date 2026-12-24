# Python Lesson 2: Variables, Data Types and Input
# Section: Example 10: Lining up a bill in columns
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

print(f"{'LAKSHMI STORES':^32}")
print("-" * 32)
print(f"{'Item':<14}{'Qty':>4}{'Amount':>14}")
print(f"{'Basmati rice':<14}{2:>4}{2 * 98.5:>14,.2f}")
print(f"{'Sunflower oil':<14}{1:>4}{165:>14,.2f}")
print("-" * 32)
print(f"{'Total':<18}{2 * 98.5 + 165:>14,.2f}")
