# Python Lesson 3: Decisions with if, elif and else
# Section: Example 8: Separate ifs versus one chain
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

total = 1200
if total >= 500:
    print("Free delivery")
if total >= 1000:
    print("Free gift")
print("--- tier ---")
if total >= 2000:
    print("Gold tier")
elif total >= 1000:
    print("Silver tier")
elif total >= 500:
    print("Bronze tier")
