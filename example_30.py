# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 5. Electricity slabs
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

units = int(input("Units: "))
if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 3
else:
    bill = 100 * 3 + (units - 200) * 5
print(f"Bill: Rs {bill:,}")
