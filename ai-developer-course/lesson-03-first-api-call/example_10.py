# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 8: Print a backoff schedule
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import random

rng = random.Random(42)          # fixed seed: same numbers every run
for attempt in range(6):
    backoff = 2 ** attempt
    capped = min(30, backoff)
    print(f"try {attempt + 1}: backoff {backoff:>2}, capped {capped:>2}, "
          f"jitter {rng.uniform(0, capped):5.2f}")
