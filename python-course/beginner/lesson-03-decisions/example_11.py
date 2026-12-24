# Python Lesson 3: Decisions with if, elif and else
# Section: Example 10: not, and the order of and and or
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

bill_paid = False
is_member = True
festival_day = False
total = 800
if not bill_paid:
    print("Reminder: your last bill is unpaid")
print(is_member or festival_day and total > 1000)
print((is_member or festival_day) and total > 1000)
