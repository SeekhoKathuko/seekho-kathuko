# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 5: Read Retry-After
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def wait_for(header, fallback):
    return float(header) if header and header.isdigit() else fallback

print(wait_for("5", 1.0), wait_for(None, 1.0), wait_for("soon", 2.5))
