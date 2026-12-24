# AI Developer Lesson 4: System Prompts and Roles
# Section: Real-time scenario 2: The grocery bot that promised refunds
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

import re

chats = [
    {"chat": 301, "order_total": 1250.00, "bot": "Sure! We will refund your full amount today."},
    {"chat": 302, "order_total": 480.50,  "bot": "Your order left our Chennai store at 9 am."},
    {"chat": 303, "order_total": 2399.00, "bot": "No problem, I will refund it right away."},
    {"chat": 304, "order_total": 760.00,  "bot": "Sorry about that. Our team will check and confirm."},
    {"chat": 305, "order_total": 315.25,  "bot": "Refund done! You also get 20% off next time."},
]
PROMISE = re.compile(r"(will|'ll) refund|refund (done|processed|approved)|\d+% off")

flagged = [c for c in chats if PROMISE.search(c["bot"].lower())]
at_risk = sum(c["order_total"] for c in flagged)
print(f"Chats checked: {len(chats)} | Risky promises: {len(flagged)}")
for c in flagged:
    print(f'  Chat {c["chat"]}: Rs {c["order_total"]:,.2f} | {c["bot"]}')
print(f"Money promised without approval: Rs {at_risk:,.2f}")
