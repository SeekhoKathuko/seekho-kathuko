# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Real-time scenario 4: Flaky network behind a company proxy, Hyderabad bank office
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import random
import fake_ai
from ai_client import ask_ai, AIError

random.seed(2)
fake_ai.plan("connection", "timeout", "connection", "connection")
try:
    ask_ai("ping", tries=4, sleep=lambda s: None)
except AIError as err:
    print("Final:", err)

fake_ai.plan("timeout", "Connected through the proxy.")
print(ask_ai("ping", sleep=lambda s: None))
