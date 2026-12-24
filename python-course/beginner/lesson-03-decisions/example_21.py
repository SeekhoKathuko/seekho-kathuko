# Python Lesson 3: Decisions with if, elif and else
# Section: Real-time scenario 3: Server CPU and disk alert levels
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-3-decisions.html

cpu = 78
disk = 96
if cpu >= 90 or disk >= 95:
    level = "CRITICAL"
elif cpu >= 75 or disk >= 85:
    level = "WARNING"
else:
    level = "OK"
print(f"CPU {cpu}%  Disk {disk}%  Level: {level}")
