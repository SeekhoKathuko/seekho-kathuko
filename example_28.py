# Python Lesson 2: Variables, Data Types and Input
# Section: Solution 7
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

PACK_MB = 1.5 * 1024
used_mb = float(input("MB used: "))
print(f"Used: {used_mb / PACK_MB:.1%}")
print(f"Left: {PACK_MB - used_mb:,.1f} MB")
