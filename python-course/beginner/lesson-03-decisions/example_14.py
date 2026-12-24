# Python Lesson 3: Decisions with if, elif and else
# Section: Example 12: The same login, flattened with guard clauses
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

username = "arjun.k"
password = "Mango@2026"
locked = True
if username != "arjun.k":
    print("Unknown user")
elif password != "Mango@2026":
    print("Wrong password")
elif locked:
    print("Account locked. Contact the college office.")
else:
    print("Welcome, Arjun!")
