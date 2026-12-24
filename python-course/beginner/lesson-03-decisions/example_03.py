# Python Lesson 3: Decisions with if, elif and else
# Section: Example 3: ATM: give cash only when the balance is enough
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

balance = 2500
withdraw = 2000
if balance >= withdraw:
    balance = balance - withdraw
    print("Please take your cash: Rs", withdraw)
    print("Remaining balance: Rs", balance)
print("Thank you for banking with us")
