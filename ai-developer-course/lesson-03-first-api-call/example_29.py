# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 7: Trim history but keep the system message
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def trim(messages, keep):
    system = [m for m in messages if m["role"] == "system"]
    others = [m for m in messages if m["role"] != "system"]
    return system + others[-keep:]

chat = [{"role": "system", "content": "Be brief."}] + [
        {"role": "user", "content": f"q{n}"} for n in range(1, 6)]
print([m["content"] for m in trim(chat, 2)])
