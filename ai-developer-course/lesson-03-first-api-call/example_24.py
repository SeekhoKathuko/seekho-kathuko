# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 2: Retry or not
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def should_retry(code):
    return code == 429 or 500 <= code <= 504

print([c for c in (200, 401, 429, 500, 503, 504, 505) if should_retry(c)])
