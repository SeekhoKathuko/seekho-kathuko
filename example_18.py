# Python Lesson 2: Variables, Data Types and Input
# Section: Real-time scenario 5: Mobile data usage for a telecom chat agent
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

MB_PER_GB = 1024
DAILY_LIMIT_GB = 2
used_mb = 0
used_mb += 812.4     # video call
used_mb += 655.9     # app updates
used_mb += 409.7     # streaming
left_mb = max(DAILY_LIMIT_GB * MB_PER_GB - used_mb, 0)
print(f"Used: {used_mb:,.1f} MB ({used_mb / MB_PER_GB:.2f} GB)")
print(f"Left: {left_mb:,.1f} MB | Limit used: {used_mb / (DAILY_LIMIT_GB * MB_PER_GB):.0%}")
print(f"App updates alone: {655.9 / used_mb:.0%} of today's data")
