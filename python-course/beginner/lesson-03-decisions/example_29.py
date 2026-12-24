# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 4. Movie ticket price
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

age = int(input("Age: "))
day = input("Day: ").strip().lower()
price = 200                      # example price for practice
if age < 12 or age >= 60:
    price = price / 2
if day == "tuesday":
    price = price - 50
print(f"Ticket: Rs {price:.2f}")
