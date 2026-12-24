# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 2: Read the key safely and show it masked
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os

def get_api_key(name="AI_API_KEY"):
    key = os.environ.get(name, "").strip()
    if not key:
        raise SystemExit(f"{name} is not set. Set it in your terminal or .env file.")
    if key[0] in "'\"" or " " in key:
        raise SystemExit(f"{name} contains quotes or spaces. Remove them.")
    return key

def mask(key):
    return key[:3] + "..." + key[-4:] if len(key) > 8 else "****"

print("Key loaded:", mask(get_api_key()))
