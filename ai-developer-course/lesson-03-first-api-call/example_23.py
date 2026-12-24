# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 1: Mask a key
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def mask(key):
    return key[:4] + "..." + key[-2:] if len(key) > 8 else "****"

print(mask("sk-practice-1234"), mask("short"))
