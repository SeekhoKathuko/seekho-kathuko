# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 11: Use ask_ai() in a script
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import sys
import logging
import fake_ai
from ai_client import ask_ai, AIError, usage_total

logging.basicConfig(stream=sys.stdout, format="%(levelname)s %(name)s: %(message)s", force=True)
fake_ai.plan(429, "Access", 403)
print(ask_ai("Classify: I forgot my password", max_tokens=5, sleep=print))
try:
    ask_ai("Classify: printer jam", sleep=print)
except AIError as err:
    print("Could not answer:", err)
print(usage_total)
