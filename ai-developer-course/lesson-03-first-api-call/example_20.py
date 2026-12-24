# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Debugging walkthrough: a key that is not there
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os
key = os.environ.get("AI_KEY")
headers = {"Authorization": "Bearer " + key}
