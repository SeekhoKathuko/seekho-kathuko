# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 1: Build a message list for the shop helper
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

def make_messages(system_prompt, user_text):
    """Return the list of messages most chat APIs expect."""
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_text},
    ]

SYSTEM = "You are the support helper for Lakshmi Stores. Answer only order questions."
messages = make_messages(SYSTEM, "Where is my order 1042?")

for number, msg in enumerate(messages, start=1):
    print(number, msg["role"].ljust(9), "|", msg["content"])
print("Total messages:", len(messages))
