# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 1: Turn a Python dictionary into JSON and back
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import json

body = {"model": "MODEL_NAME", "stream": False, "stop": None,
        "messages": [{"role": "user", "content": "नमस्ते"}]}
text = json.dumps(body, ensure_ascii=False)
print(text)
print(json.dumps("नमस्ते"))
print(json.loads(text) == body)
