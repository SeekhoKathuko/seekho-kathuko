# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 8: Startup budget forecast
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

users, GROWTH = 1500, 0.25
CHATS, COST_PER_CHAT, BUDGET = 30, 0.20, 25_000

month = 1
while True:
    bill = users * CHATS * COST_PER_CHAT
    print(f"Month {month}: {users:,.0f} users, Rs {bill:,.2f}")
    if bill > BUDGET:
        print(f"The bill first crosses Rs {BUDGET:,} in month {month}.")
        break
    users *= 1 + GROWTH
    month += 1
