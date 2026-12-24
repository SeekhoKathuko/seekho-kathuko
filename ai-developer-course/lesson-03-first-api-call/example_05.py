# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 4: A provider-neutral request builder
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os

API_URL = os.environ.get("AI_API_URL", "https://api.example-ai.com/v1/chat")
MODEL = os.environ.get("AI_MODEL", "MODEL_NAME")

def build_request(prompt, system=None, max_tokens=300, temperature=0.2):
    if not prompt.strip():
        raise ValueError("prompt is empty")
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": prompt})
    headers = {"Authorization": "Bearer " + os.environ["AI_API_KEY"],
               "Content-Type": "application/json"}
    body = {"model": MODEL, "messages": messages,
            "max_tokens": max_tokens, "temperature": temperature}
    return API_URL, headers, body

url, headers, body = build_request("Parcel to 411014 is 3 days late. Summarise.",
                                   system="You are a polite support assistant.",
                                   max_tokens=60)
print("POST", url)
print({**headers, "Authorization": "Bearer ****"})
print(body)
