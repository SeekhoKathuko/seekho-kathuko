# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 8: Retry failures at the end
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import fake_ai
from ai_client import ask_ai, AIError

fake_ai.plan("ok 1", 503, "ok 3", "ok 4", 503, "ok 2", "ok 5")
tickets = {n: f"ticket {n}" for n in range(1, 6)}
results, failed = {}, []
for n, text in tickets.items():
    try:
        results[n] = ask_ai(text, tries=1)
    except AIError:
        failed.append(n)
for n in failed:
    try:
        results[n] = ask_ai(tickets[n])
    except AIError as err:
        print("still failing:", n, err)
print(sorted(results.items()))
