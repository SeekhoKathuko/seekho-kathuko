# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 4: Backoff without jitter
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def delays(tries, base=1, cap=30):
    return [min(cap, base * 2 ** n) for n in range(tries)]

print(delays(7))
