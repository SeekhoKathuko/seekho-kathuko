# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 7: One call, every outcome handled
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os
import fake_ai as requests          # live: import requests

URL = "https://api.example-ai.com/v1/chat"
BODY = {"model": "MODEL_NAME", "messages": [{"role": "user", "content": "Hi"}]}

def call_once(key):
    try:
        r = requests.post(URL, headers={"Authorization": "Bearer " + key},
                          json=BODY, timeout=(5, 60))
    except requests.Timeout:
        return "RETRY timed out"
    except requests.ConnectionError:
        return "RETRY no connection (network, proxy or DNS)"
    if r.status_code == 200:
        return "OK    " + r.json()["output"][0]["text"]
    message = r.json().get("error", {}).get("message", r.text[:80])
    if r.status_code in (429, 500, 502, 503, 504):
        return f"RETRY {r.status_code} {message}"
    return f"STOP  {r.status_code} {message}"

requests.plan("Namaste!", 429, 503, "timeout", "connection")
for _ in range(5):
    print(call_once(os.environ["AI_API_KEY"]))
print(call_once("sk-typo"))
