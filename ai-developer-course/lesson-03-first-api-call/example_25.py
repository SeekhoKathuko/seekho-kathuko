# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 3: Count tokens safely
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def tokens(data):
    usage = data.get("usage") or {}
    return usage.get("input_tokens", 0) + usage.get("output_tokens", 0)

print(tokens({"usage": {"input_tokens": 120, "output_tokens": 30}}), tokens({}))
