# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 6: A safe reader that explains failures
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def read_text(data):
    if not isinstance(data, dict):
        raise ValueError("reply is not a JSON object")
    if "error" in data:
        raise ValueError("server error: " + data["error"].get("message", "?"))
    parts = data.get("output") or []
    text = "".join(p.get("text", "") for p in parts if p.get("type") == "text")
    if not text.strip():
        raise ValueError("no answer text (it may have been filtered)")
    return text.strip()

samples = [{"output": [{"type": "text", "text": "Delivery on Monday."}]},
           {"error": {"message": "Rate limit reached"}},
           {"output": []},
           ["not", "a", "dict"]]
for data in samples:
    try:
        print("OK  ", read_text(data))
    except ValueError as err:
        print("FAIL", err)
