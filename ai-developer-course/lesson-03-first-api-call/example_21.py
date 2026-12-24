# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Debugging walkthrough: a key that is not there
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os
key = os.environ.get("AI_API_KEY", "").strip()
if not key:
    raise SystemExit("AI_API_KEY is not set.")
headers = {"Authorization": "Bearer " + key}
print("Headers ready, key length", len(key))
