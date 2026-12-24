# Python Lesson 3: Decisions with if, elif and else
# Section: Real-time scenario 4: Leave approval rules for HR
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

leave_type = " Casual ".strip().lower()
days = 3
balance = 8
notice_days = 1
if days > 15:
    print("Sent to manager for approval")
elif days > balance:
    print(f"Rejected: only {balance} days left")
elif leave_type == "casual" and notice_days < 2:
    print("Rejected: casual leave needs 2 days' notice")
else:
    print(f"Approved: {days} days of {leave_type} leave")
