# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 7. Login with three conditions
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

failed = 1
user = input("Username: ").strip().lower()
pin = input("PIN: ").strip()
if failed >= 3:
    print("Card blocked. Visit the branch.")
elif user != "meena":
    print("Unknown user")
elif pin != "4321":
    print("Wrong PIN. Tries left:", 3 - failed - 1)
else:
    print("Welcome, Meena")
