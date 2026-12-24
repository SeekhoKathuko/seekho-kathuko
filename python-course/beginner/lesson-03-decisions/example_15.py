# Python Lesson 3: Decisions with if, elif and else
# Section: Real-time scenario 2: ATM withdrawal with balance and daily limit
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

DAILY_LIMIT = 25000      # example limit for practice
balance = 18000
withdrawn_today = 15000
amount = int(input("Amount: Rs "))
if amount <= 0 or amount % 100 != 0:
    print("Enter a positive multiple of Rs 100.")
elif amount > balance:
    print(f"Insufficient balance. Available: Rs {balance:,}")
elif withdrawn_today + amount > DAILY_LIMIT:
    left = DAILY_LIMIT - withdrawn_today
    print(f"Daily limit reached. You can take Rs {left:,} more today.")
else:
    balance = balance - amount
    print(f"Take your cash: Rs {amount:,}. Balance: Rs {balance:,}")
