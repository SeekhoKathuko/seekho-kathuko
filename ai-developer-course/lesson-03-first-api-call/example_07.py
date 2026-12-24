# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 5: Send the first request
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os
import fake_ai as requests          # live: import requests

URL = "https://api.example-ai.com/v1/chat"
body = {"model": "MODEL_NAME", "max_tokens": 100,
        "messages": [{"role": "user", "content": "Explain a token in one line."}]}
good = {"Authorization": "Bearer " + os.environ["AI_API_KEY"]}

requests.plan("A token is a small piece of text, often part of a word.")
r = requests.post(URL, headers=good, json=body, timeout=(5, 60))
print(r.status_code, r.ok)
print(r.json())

r = requests.post(URL, headers={"Authorization": "Bearer sk-typo"}, json=body, timeout=(5, 60))
print(r.status_code, r.ok, r.json()["error"]["message"])
