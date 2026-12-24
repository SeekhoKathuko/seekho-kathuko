# Python Lesson 3: Decisions with if, elif and else
# Section: Example 13: Truthy and falsy in a visitor register
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

print(bool(0), bool(""), bool(None), bool("0"), bool(" "))
visitor_name = ""
if not visitor_name:
    print("Name is required")
phone = None
if phone is None:
    print("Phone not given")
