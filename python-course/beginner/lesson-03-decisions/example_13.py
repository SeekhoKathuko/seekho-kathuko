# Python Lesson 3: Decisions with if, elif and else
# Section: 7. Nested if, and when to flatten it
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

if username == "arjun.k":
    if password == "Mango@2026":
        if not locked:
            print("Welcome, Arjun!")
        else:
            print("Account locked")
    else:
        print("Wrong password")
else:
    print("Unknown user")
