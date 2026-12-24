# Python Lesson 2: Variables, Data Types and Input
# Section: Real-time scenario 3: Disk space alert for IT support
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/python-for-beginners-lesson-2-variables.html

BYTES_PER_GB = 1024 ** 3
ALERT_AT = 0.85           # alert when 85% full
total_bytes = 536870912000
used_bytes = 471268986880

used_fraction = used_bytes / total_bytes
free_gb = (total_bytes - used_bytes) / BYTES_PER_GB
print(f"Server fs-cbe-02: {used_fraction:.1%} used, {free_gb:,.1f} GB free")
print(f"Raise ticket: {used_fraction >= ALERT_AT}")
