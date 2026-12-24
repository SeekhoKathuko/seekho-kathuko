# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Real-time scenario 3: Translating 500 customer replies under rate limits, Lucknow support desk
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import fake_ai
from ai_client import ask_ai, AIError

steps = []
for n in range(1, 501):
    steps += [429] if n in (120, 121, 330) else []
    steps.append(f"Reply {n}: my order has not arrived yet.")
fake_ai.plan(*steps)

done, failed, waits = {}, [], []
for n in range(1, 501):
    try:
        done[n] = ask_ai(f"Translate to English: mera order nahi aaya ({n})",
                         max_tokens=60, sleep=waits.append)
    except AIError as err:
        failed.append((n, str(err)))
    if n % 100 == 0:
        print(f"checkpoint {n}: {len(done)} saved")   # real code: write a file
print(f"done {len(done)}, failed {len(failed)}, waited {sum(waits):.0f} s in {len(waits)} pauses")
