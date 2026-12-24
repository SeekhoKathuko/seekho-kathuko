# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 10: Join streamed pieces
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import json

lines = ['data: {"delta": "Payment gateway "}', "",
         'data: {"delta": "restored at "}', 'data: {"delta": "09:14."}',
         "data: [DONE]"]
pieces = []
for line in lines:
    if not line.startswith("data: "):
        continue                       # blank keep-alive line
    payload = line[6:]
    if payload == "[DONE]":
        break
    piece = json.loads(payload)["delta"]
    pieces.append(piece)
    print(piece, end="", flush=True)
print(f"\n[{len(pieces)} pieces saved]")
