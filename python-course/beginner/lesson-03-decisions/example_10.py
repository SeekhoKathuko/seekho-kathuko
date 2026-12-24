# Python Lesson 3: Decisions with if, elif and else
# Section: Example 9: Free delivery by order value and pin code
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

order_total = 650
pin_code = "600042"
big_enough = order_total >= 500
nearby = pin_code in ["600041", "600042", "600043"]
if big_enough and nearby:
    print("Free delivery!")
elif nearby:
    print("Add Rs", 500 - order_total, "more for free delivery")
else:
    print("Sorry, we do not deliver to", pin_code, "yet")
