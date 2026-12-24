# Python Lesson 3: Decisions with if, elif and else
# Section: Real-time scenario 1: Electricity slab bill for a housing society
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

# Example rates for practice
units = int(input("Units used: "))
if units < 0:
    print("Error: check the meter reading.")
else:
    if units <= 100:
        bill = 0
    elif units <= 200:
        bill = (units - 100) * 3.00
    elif units <= 500:
        bill = 100 * 3.00 + (units - 200) * 5.00
    else:
        bill = 100 * 3.00 + 300 * 5.00 + (units - 500) * 7.50
    print(f"Units: {units}  Bill: Rs {bill:,.2f}")
