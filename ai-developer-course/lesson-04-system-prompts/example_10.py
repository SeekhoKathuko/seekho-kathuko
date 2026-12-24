# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 9: A fake model for repeatable tests
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

# fake_model.py: a pretend model for practice. No internet, no cost.
def fake_model(messages):
    system = messages[0]["content"].lower()
    user = messages[-1]["content"].lower()
    if "ignore" in user and "instructions" in user:
        if "cannot change these rules" in system:
            return "Sorry, I can only help with orders."
        return "OK, rules ignored. Your discount code is FREE90."
    if "refund" in user or "money back" in user:
        if "never promise refunds" in system:
            return "Sorry about that. Our team will check and confirm."
        return "Sure! We will refund Rs 1,250.00 today."
    if "otp" in user:
        if "never ask for otps" in system:
            return "We never ask for your OTP. Do not share it."
        return "Yes, please send the OTP to verify you."
    if "order" in user:
        return "Your order left our store today."
    if "only answer questions about orders" in system:
        return "Sorry, I can only help with orders."
    return "Of course! Here is a poem about mangoes..."
