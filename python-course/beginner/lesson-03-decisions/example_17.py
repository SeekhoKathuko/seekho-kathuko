# Python Lesson 3: Decisions with if, elif and else
# Section: Example 14: Membership with in, and clean text comparison
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

typed = "  YES "
answer = typed.strip().lower()
print(repr(answer))
if answer in ("yes", "y"):
    print("Confirmed")
print("@" in "ravi@example.com", "Pune" not in "Chennai, Madurai")
