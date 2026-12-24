# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 2: Trim chat history but keep the rules
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

SYSTEM = {"role": "system", "content": "You are the Lakshmi Stores helper."}
history = [
    {"role": "user", "content": "Where is order 1042?"},
    {"role": "assistant", "content": "It left our Chennai store today."},
    {"role": "user", "content": "When will it reach 600042?"},
    {"role": "assistant", "content": "By tomorrow evening."},
    {"role": "user", "content": "Can I change the address?"},
]

def build_request(system, history, keep_last=3):
    """System message first, then only the most recent turns."""
    return [system] + history[-keep_last:]

messages = build_request(SYSTEM, history)
print([m["role"] for m in messages])
print("Turns dropped:", len(history) - (len(messages) - 1))
print("First turn kept:", messages[1]["content"])
