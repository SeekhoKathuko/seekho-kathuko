# Python Lesson 3: Decisions with if, elif and else
# Section: Solution 6. Password strength
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

pw = input("Password: ")
if len(pw) >= 12 and ("@" in pw or "#" in pw):
    print("Strong")
elif len(pw) >= 8:
    print("Medium")
else:
    print("Weak")
