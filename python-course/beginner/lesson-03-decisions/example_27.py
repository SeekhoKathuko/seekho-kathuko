# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 2. Temperature advice
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

temp = float(input("Temperature in Celsius: "))
if temp < 15:
    print("Cold")
elif 15 <= temp < 30:
    print("Pleasant")
else:
    print("Hot")
