# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 12: Approve model-proposed actions in code
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

ALLOWED_ACTIONS = {"track_order", "create_ticket"}    # least privilege: no refunds
MAX_TICKETS_PER_CHAT = 2

def approve(action, customer_id, tickets_so_far):
    """Decide in code whether an action proposed by the model may run."""
    kind = action.get("type")
    if kind not in ALLOWED_ACTIONS:
        return False, f"'{kind}' is not allowed for the chat bot"
    if action.get("customer_id") != customer_id:
        return False, "order belongs to another customer"
    if kind == "create_ticket" and tickets_so_far >= MAX_TICKETS_PER_CHAT:
        return False, "ticket limit reached"
    return True, "ok"

proposed = [
    {"type": "track_order", "customer_id": "C-501", "order": 1042},
    {"type": "refund", "customer_id": "C-501", "amount": 1250.00},
    {"type": "track_order", "customer_id": "C-777", "order": 2210},
    {"type": "create_ticket", "customer_id": "C-501"},
]
for a in proposed:
    ok, why = approve(a, customer_id="C-501", tickets_so_far=2)
    print("RUN " if ok else "STOP", a["type"].ljust(13), "-", why)
