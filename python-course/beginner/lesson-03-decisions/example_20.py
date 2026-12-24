# Python Lesson 3: Decisions with if, elif and else
# Section: Example 17: Help desk ticket priority
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

code = "p2"
match code.upper():
    case "P1":
        print("Critical: respond in 15 minutes")
    case "P2" | "P3":
        print("Normal: respond within 4 hours")
    case _:
        print("Unknown priority code")
