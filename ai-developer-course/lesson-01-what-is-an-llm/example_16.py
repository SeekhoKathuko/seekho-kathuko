# AI Developer Lesson 1: What Is an LLM?
# Section: Example 12: A ticket classifier with every safety step
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

ALLOWED = {"HARDWARE", "SOFTWARE", "ACCESS"}

def call_model(messages):
    """Offline stand-in for a real model. Returns messy text on purpose."""
    text = messages[-1]["content"].lower()
    if "password" in text:
        return "access"
    if "screen" in text:
        return "Hardware."
    return "Maybe software, but it could also be..."

def classify_ticket(ticket):
    ticket = ticket.strip()
    if not ticket:                                         # 1. check input
        return "EMPTY_TICKET"
    messages = [                                           # 2. build prompt
        {"role": "system", "content": "Reply with one word: HARDWARE, SOFTWARE or ACCESS."},
        {"role": "user", "content": ticket[:2000]},
    ]
    answer = call_model(messages).strip().strip(".").upper()   # 3. call, 4. clean
    return answer if answer in ALLOWED else "NEEDS_HUMAN"      # 5. safe fallback

for t in ["Forgot my password", "Laptop screen cracked", "Accounts app closes on GST file", "  "]:
    print(f"{t!r:34} -> {classify_ticket(t)}")
